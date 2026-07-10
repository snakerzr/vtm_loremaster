import asyncio
import contextlib
import logging
import os
import socket
import subprocess
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
from httpx_socks import AsyncProxyTransport

logger = logging.getLogger(__name__)


class SSHTunnelManager:
    def __init__(
        self,
        ssh_host: str,
        ssh_port: int,
        ssh_user: str,
        ssh_pkey: str,
    ):
        self.ssh_host = ssh_host
        self.ssh_port = ssh_port
        self.ssh_user = ssh_user
        self.ssh_pkey = ssh_pkey
        self._process: subprocess.Popen | None = None
        self._local_port: int | None = None

    def _known_hosts_path(self) -> str:
        path = os.path.expanduser("~/.ssh/known_hosts")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        return path

    def _get_free_port(self) -> int:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(("", 0))
            return s.getsockname()[1]

    def is_alive(self) -> bool:
        return self._process is not None and self._process.poll() is None

    def proxy_url(self) -> str | None:
        if self._local_port is None:
            return None
        return f"socks5://127.0.0.1:{self._local_port}"

    async def _check_location(self, proxy_url: str):
        """
        Strictly checks the location of the IP tunnel through several services.
        Throws ConnectionError if:
        1. Any service confirmed that this is RU.
        2. No service could confirm the location (Fail Closed).
        """
        transport = AsyncProxyTransport.from_url(proxy_url)

        check_services = [
            {
                "url": "http://ip-api.com/json/",
                "country_field": "countryCode",
                "status_field": "status",
                "status_ok": "success",
                "ip_field": "query",
            },
            {
                "url": "https://ipapi.co/json/",
                "country_field": "country_code",
                "ip_field": "ip",
            },
            {
                "url": "https://ipwho.is/",
                "country_field": "country_code",
                "status_field": "success",
                "status_ok": True,
                "ip_field": "ip",
            },
        ]

        last_error = None
        verified = False

        async with httpx.AsyncClient(transport=transport, timeout=10.0) as client:
            for service in check_services:
                try:
                    logger.info("Checking tunnel location via %s...", service["url"])
                    resp = await client.get(service["url"])
                    if resp.status_code != 200:
                        logger.warning(
                            "Service %s returned status %s",
                            service["url"],
                            resp.status_code,
                        )
                        continue

                    data = resp.json()

                    if (
                        "status_field" in service
                        and data.get(service["status_field"]) != service["status_ok"]
                    ):
                        logger.warning(
                            "Service %s returned unsuccessful application status",
                            service["url"],
                        )
                        continue

                    country_code = data.get(service["country_field"])
                    ip = data.get(service["ip_field"])

                    if not country_code:
                        logger.warning("Service %s did not return country code", service["url"])
                        continue

                    if str(country_code).lower() == "ru":
                        logger.error(
                            "SECURITY ALERT: Tunnel IP (%s) is in Russia (RU) according to %s!",
                            ip,
                            service["url"],
                        )
                        raise ConnectionError(
                            f"Forbidden location: RU detected via {service['url']}. Aborting."
                        )

                    logger.info(
                        "Tunnel location verified via %s: %s, IP: %s",
                        service["url"],
                        country_code,
                        ip,
                    )
                    verified = True
                    break

                except httpx.HTTPError as e:
                    logger.warning("Service %s unavailable: %s", service["url"], e)
                    last_error = e
                    continue
                except ConnectionError:
                    raise
                except Exception as e:
                    logger.error("Unexpected error checking %s: %s", service["url"], e)
                    last_error = e
                    continue

        if not verified:
            msg = (
                "Strict location check FAILED. No service could verify IP location. "
                f"Last error: {last_error}"
            )
            logger.critical(msg)
            raise ConnectionError(msg)

    def stop(self):
        if self._process:
            logger.info("Closing SSH tunnel process...")
            self._process.terminate()
            try:
                self._process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                self._process.kill()
            self._process = None

    async def _spawn_tunnel(self) -> str:
        if not self._local_port:
            self._local_port = self._get_free_port()
        proxy_url = f"socks5://127.0.0.1:{self._local_port}"

        key_path = os.path.expanduser(self.ssh_pkey)

        cmd = [
            "ssh",
            "-D",
            str(self._local_port),
            "-N",
            "-i",
            key_path,
            "-p",
            str(self.ssh_port),
            "-o",
            "StrictHostKeyChecking=accept-new",
            "-o",
            f"UserKnownHostsFile={self._known_hosts_path()}",
            f"{self.ssh_user}@{self.ssh_host}",
        ]

        logger.info("Starting SSH SOCKS tunnel on port %s...", self._local_port)

        self._process = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
        )

        is_active = False
        for _ in range(20):
            if self._process.poll() is not None:
                _, stderr = self._process.communicate()
                err_msg = stderr.decode(errors="replace").strip()
                raise ConnectionError(f"SSH process exited immediately. Error: {err_msg}")

            try:
                reader, writer = await asyncio.open_connection("127.0.0.1", self._local_port)
                writer.close()
                await writer.wait_closed()
                is_active = True
                break
            except (ConnectionRefusedError, OSError):
                await asyncio.sleep(0.2)
                continue

        if not is_active:
            self.stop()
            raise TimeoutError("SSH Tunnel timed out waiting for port to open")

        await self._check_location(proxy_url)
        logger.info("SSH SOCKS tunnel is active.")
        return proxy_url

    async def start(self) -> str:
        """
        Starts the SSH dynamic tunnel (SOCKS5) via system `ssh` command.
        Returns the local proxy URL (socks5://127.0.0.1:local_port).
        """
        if self.is_alive() and self._local_port:
            return f"socks5://127.0.0.1:{self._local_port}"

        self.stop()
        return await self._spawn_tunnel()

    async def ensure_running(self) -> str:
        """Перезапускает туннель на том же локальном порту, если процесс умер."""
        if self.is_alive() and self._local_port:
            return f"socks5://127.0.0.1:{self._local_port}"

        logger.warning(
            "SSH tunnel is down, restarting on port %s...",
            self._local_port or "auto",
        )
        self.stop()
        return await self._spawn_tunnel()

    async def run_watchdog(self, interval: float = 30.0) -> None:
        """Фоновая проверка: перезапуск туннеля при падении ssh-процесса."""
        try:
            while True:
                await asyncio.sleep(interval)
                if not self.is_alive():
                    await self.ensure_running()
        except asyncio.CancelledError:
            raise


@asynccontextmanager
async def socks_tunnel(
    *,
    ssh_host: str,
    ssh_port: int,
    ssh_user: str,
    ssh_pkey: str,
    watchdog_interval: float = 30.0,
) -> AsyncIterator[str]:
    """Поднимает SSH SOCKS-туннель с watchdog и отдаёт proxy URL."""
    manager = SSHTunnelManager(
        ssh_host=ssh_host,
        ssh_port=ssh_port,
        ssh_user=ssh_user,
        ssh_pkey=ssh_pkey,
    )
    watchdog_task: asyncio.Task | None = None

    try:
        proxy_url = await manager.start()
        logger.info("SSH tunnel started: %s", proxy_url)
        watchdog_task = asyncio.create_task(manager.run_watchdog(watchdog_interval))
        yield proxy_url
    finally:
        if watchdog_task is not None:
            watchdog_task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await watchdog_task
        manager.stop()
