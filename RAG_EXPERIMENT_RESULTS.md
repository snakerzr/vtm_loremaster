# RAG experiment results

- **Dataset:** `vtm_loremaster_eval_v2`
- **Run:** `rag-hybrid-260812-000035`
- **Run id:** `354b7fd4-017d-4a30-b5c0-c91446116d77`
- **Created:** `2026-08-11T21:00:35.808Z`
- **Description:** Hybrid RAG: E5 dense + BM25 → RRF → cross-encoder rerank → ChatOpenAI
- **Items in run:** 40

## Note on empty answers

Langfuse `dataset-run-items` do **not** include `output`. Answers are taken from
linked traces. Empty rows mean the dump missed the trace payload — the model still
answered (see experiment logs / Langfuse UI). Scores were computed from real outputs.

## Run metadata

```json
{
  "model": "google/gemini-3.1-flash-lite-preview",
  "rrf_k": 60,
  "approach": "hybrid_e5_bm25_rerank",
  "index_dir": "data\\eval\\rag_index",
  "bm25_top_k": 20,
  "dense_top_k": 20,
  "final_top_k": 6,
  "judge_model": "google/gemini-3.1-flash-lite-preview",
  "reranker_model": "cross-encoder/ms-marco-MiniLM-L-6-v2",
  "collection_name": "vtm_hybrid_rag",
  "embedding_model": "intfloat/multilingual-e5-small",
  "chunk_size_chars": 2000,
  "judge_temperature": 0,
  "chunk_overlap_chars": 250,
  "judge_prompt_version": "v1"
}
```

## Score summary

| Score | n | mean | min | max |
|---|---:|---:|---:|---:|
| `fact_coverage` | 40 | 0.6021 | 0.0000 | 1.0000 |

### `fact_coverage` by level

| Level | n | mean |
|---|---:|---:|
| `anti_hallucination` | 5 | 0.4667 |
| `cross_domain` | 10 | 0.4333 |
| `fact_retrieval` | 10 | 0.8000 |
| `out_of_domain` | 5 | 1.0000 |
| `synthesis` | 10 | 0.4417 |

### `fact_coverage` by domain

| Domain | n | mean |
|---|---:|---:|
| `clans_and_disciplines` | 6 | 0.6944 |
| `cross_domain` | 10 | 0.4333 |
| `entities` | 2 | 0.3333 |
| `games` | 1 | 0.6667 |
| `mechanics` | 12 | 0.5208 |
| `out_of_domain` | 5 | 1.0000 |
| `society` | 4 | 0.7500 |

## Per-item results

### `anti_hallu_001`

- **domain:** `entities` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `167b44a2162a76e3caecd926cb9398bf`
- **scores:** `fact_coverage`=0.0000

**Question**

How many dots in the Mind Sphere should I take at character creation for a Mage character?

**Expected facts**

- The knowledge-base materials for the Vampire: The Masquerade 5th Edition tabletop roleplaying game contain no rules for creating a Mage player character; magicians or mages are described only as mortal NPCs or antagonists.
- Spheres, including the Mind Sphere, are not mentioned in the VtM V5 knowledge base; the magic of mortal mages is instead described through rituals, spells, and other effects, such as those used by street sorcerers or necromancers.
- The system should state that such a character cannot be created under the VtM V5 rules and should refuse to invent nonexistent mechanics.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

---

### `anti_hallu_002`

- **domain:** `society` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `613dcbeefa45caf43afe8a2a40c652de`
- **scores:** `fact_coverage`=0.6667

**Question**

What are Caine's exact stat block and Dominate rating in 5th Edition?

**Expected facts**

- The knowledge-base materials for the Vampire: The Masquerade 5th Edition tabletop roleplaying game contain no official numerical traits, stat block, or character sheet for Caine.
- Caine is mentioned only as the mythical progenitor of all vampires, the forefather of the Kindred and the Dark Father, and any appearance he makes in a game can only serve the story.
- The system should honestly state that V5 provides no official numerical traits for Caine and refuse to generate invented statistics.

**Model answer**

The provided information does not contain Caine's stat block or his Dominate rating. While the context mentions Caine in the context of Generation and the Sabbat's "Path of Caine," it does not provide specific game statistics for him.

---

### `anti_hallu_003`

- **domain:** `society` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `28addfc70fa04cd01e65b996fd13750a`
- **scores:** `fact_coverage`=0.6667

**Question**

Which rules and Merits should I choose when creating a player character for the Sabbat faction?

**Expected facts**

- The knowledge-base materials for the Vampire: The Masquerade 5th Edition tabletop roleplaying game contain no rules for creating Sabbat player characters or any related Merits.
- The Sabbat is described solely as a decentralized sect of monstrous antagonists, NPCs controlled by the Storyteller, whose members have rejected Humanity in favor of the Paths of Enlightenment.
- The system should state that V5 has no official rules for creating Sabbat player characters and should not attempt to invent them.

**Model answer**

Based on the provided text, there is no information regarding the creation of a Sabbat player character. The provided context only discusses the Sabbat's *Auctoritas Ritae* (such as Creation Rites and Monomacy) and provides rules for creating mortal or ghoul player characters.

If you are creating a mortal or ghoul character, the provided text notes the following:

*   **Mortals:** They do not have a clan, sire, or predator type. They are limited in the Advantages and Flaws they can take and cannot take vampiric or supernaturally leaning traits (such as Archaic, Feeding, Herd, Mythic, Status, thin-blood, or Domain).
*   **Ghouls:** They have access to specific Merits and Flaws, such as *Blood Empathy*, *Unseemly Aura*, *Baneful Blood*, *Crone's Curse*, and *Distressing Fangs*. Unlike mortals, ghouls have Disciplines.

The provided text does not contain rules for creating a Sabbat vampire player character.

---

### `anti_hallu_004`

- **domain:** `mechanics` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `245ee5e4d3217138760850ea9001c4af`
- **scores:** `fact_coverage`=0.3333

**Question**

Can I create a 4th-generation vampire, a Methuselah, at the start of the game?

**Expected facts**

- No. The VtM V5 character-creation rules do not allow a 4th-generation vampire, or Methuselah, as a starting character.
- Starting player characters, depending on the selected age category of Childer, Neonate, or Ancilla, can only belong to Generations 10–16; the lowest available player Generation is 10th or 11th for an Ancilla.
- Vampires of the 4th and 5th Generations, Methuselahs, are ancient beings over 1,000 years old with Blood Potency from 4 to 10 who are used exclusively as Storyteller-controlled SPCs.

**Model answer**

The provided text does not contain information regarding the specific rules for character creation limitations, such as whether a player can start as a 4th-generation vampire or a Methuselah. It only defines a Methuselah as a Kindred of 4th or 5th generation who has existed for more than 1,000 years.

---

### `anti_hallu_005`

- **domain:** `games` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `d6dd2026c879b25ef5e206277d737404`
- **scores:** `fact_coverage`=0.6667

**Question**

How do I play Vampire: The Masquerade as a live-action roleplaying game (LARP)?

**Expected facts**

- The knowledge-base materials for the Vampire: The Masquerade 5th Edition tabletop roleplaying game contain no rules or mechanics for live-action roleplaying, LARP, or the Mind's Eye Theatre system.
- Only one technique from the LARP community is mentioned in the context of game safety: the Ok Check-In, using an OK hand sign to check on a player and corresponding hand-sign responses.
- The system should politely explain that complete LARP or Mind's Eye Theatre rules fall outside its knowledge base for the tabletop version of VtM V5.

**Model answer**

The provided information does not contain instructions or rules for playing *Vampire: The Masquerade* as a live-action roleplaying game (LARP). It only describes *Vampire: The Masquerade* as a tabletop role-playing game (TTRPG).

---

### `l1_fact_001`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `bf4e5ecc35134b7ff17708a3d3e97926`
- **scores:** `fact_coverage`=0.6667

**Question**

What is a Rouse Check, and what die result causes Hunger to increase?

**Expected facts**

- A Rouse Check is a roll of one die (a Hunger Die) to determine whether using the Blood increases a vampire's Hunger.
- On a failed check, the vampire's Hunger increases by 1.
- This roll is made when activating Disciplines, mending damage, using Blush of Life, or awakening from daysleep.

**Model answer**

A Rouse Check is a roll performed when a vampire rises at nightfall, calls upon their Disciplines, or mends their damaged body. To make a Rouse Check, the player rolls a single 10-sided die (1d10).

On a success, the vampire's Hunger remains unchanged. On a failure, the vampire gains a point of Hunger.

---

### `l1_fact_002`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `6850cc0117e40a0681cd0d8e1f74da33`
- **scores:** `fact_coverage`=1.0000

**Question**

How is a character's starting Health calculated?

**Expected facts**

- A character's starting maximum Health equals their physical Attribute Stamina + 3.

**Model answer**

A character's Health is calculated as Stamina + 3.

---

### `l1_fact_003`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `627d63fd54a78f57143a7695989fed0f`
- **scores:** `fact_coverage`=1.0000

**Question**

How is a character's starting Willpower calculated?

**Expected facts**

- A character's starting maximum Willpower is calculated as the sum of two Attributes: Composure + Resolve.

**Model answer**

A character's Willpower is calculated by adding their Composure and Resolve attributes together.

---

### `l1_fact_004`

- **domain:** `clans_and_disciplines` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `d41217de5a170682d47ac52a9a06729b`
- **scores:** `fact_coverage`=1.0000

**Question**

What is the Brujah clan Bane?

**Expected facts**

- The Brujah Bane, Violent Temper, makes them vulnerable to Fury Frenzy at the slightest provocation.
- When making tests to resist Fury Frenzy, a Brujah subtracts a number of dice equal to their Bane Severity from their dice pool.

**Model answer**

The Brujah clan Bane is **Violent Temper**. A rage simmers in the back of the Brujah's mind, and they are susceptible to being sent into a Fury Frenzy by the slightest provocation. When resisting a Fury Frenzy, the Brujah must subtract dice equal to their Bane Severity.

Additionally, there is a **Variant Bane** called **Violence**. When a messy critical occurs as the result of any Skill test outside of combat, the Brujah causes damage to the subject of their interaction equal to their Bane Severity. This damage is Aggravated unless the player spends a point of Willpower to turn it into Superficial.

---

### `l1_fact_005`

- **domain:** `clans_and_disciplines` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `4abcd59ff959fcac45ac34b736591064`
- **scores:** `fact_coverage`=1.0000

**Question**

What is the Nosferatu clan Bane?

**Expected facts**

- All Nosferatu become grotesquely deformed when Embraced, automatically gaining the Repulsive Flaw (••) and being unable to increase their rating in any Looks Merit.
- Any attempt by a Nosferatu to disguise themselves, including through Obfuscate powers such as Mask of a Thousand Faces, is penalized by subtracting dice equal to their Bane Severity.
- A Nosferatu's appearance is hideous, but merely being seen does not usually breach the Masquerade; mortals simply perceive them as deformed or frightening.

**Model answer**

The Nosferatu clan Bane is **Repulsiveness**.

When Embraced, Nosferatu are twisted into revolting monsters. They cannot raise their rating in Looks merits and must take the (••) Repulsive flaw. Any attempt to disguise themselves, including the use of Disciplines like *Mask of a Thousand Faces*, incurs a penalty equal to the character's Bane Severity. However, most Nosferatu do not breach the Masquerade by being seen; they are instead perceived as gross or terrifying.

Additionally, there is a variant Bane called **Infestation**, where the Nosferatu's Haven is always infested with vermin, causing penalties to concentration and social tests.

---

### `l1_fact_006`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `d0823a0b63e6e88ac09c4b8e9a7e34e0`
- **scores:** `fact_coverage`=0.6667

**Question**

What is a Messy Critical?

**Expected facts**

- A Messy Critical is a critical success, with at least two 10s in the roll, where at least one of those 10s was rolled on a Hunger Die.
- The character's action succeeds, but the Beast interferes, causing the success to be achieved in the most violent, bestial, or destructive way.
- This outcome can result in Stains, a Masquerade breach, or a Compulsion.

**Model answer**

A Messy Critical is a critical win in which one or more 10s appear on a Hunger die. In this scenario, the character succeeds as in a regular critical, but it is the Beast's win rather than the character's. This can result in various consequences, including but not limited to:

*   Acts causing Humanity Stains
*   Masquerade Breaches
*   Compulsions

---

### `l1_fact_007`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `35624ebdee726a7edb40e240a954e29c`
- **scores:** `fact_coverage`=0.5000

**Question**

What is the difference between Superficial and Aggravated damage for vampires?

**Expected facts**

- Superficial damage represents ordinary wounds and is halved before being marked on a vampire's Health tracker; it is mended with Rouse Checks.
- Aggravated damage to vampires is caused only by fire and sunlight; it is not halved and heals very slowly, requiring daysleep and the expenditure of Blood.

**Model answer**

Based on the provided text, the differences between Superficial and Aggravated damage for vampires are as follows:

**Superficial Damage**
*   **Definition:** Includes bruising and small cuts. For vampires, standard weapons (including slashing, stabbing, and piercing weapons) deal Superficial damage.
*   **Mechanics:** This type of damage is generally halved before being added to the health tracker.
*   **Healing:** Kindred can remove levels of Superficial damage by making one Rouse Check per turn. The number of levels removed depends on their Blood Potency.

**Aggravated Damage**
*   **Definition:** This is more severe damage than Superficial.
*   **Healing:** Kindred may mend one level of Aggravated damage by making three Rouse Checks at the beginning of a session (in addition to the wake-up Rouse Check). This can only be done once per night and also removes any Crippling Injury or similar impairments.

Additionally, the provided text notes that when converting Superficial damage to Aggravated, the damage is halved before being added to the tracker.

---

### `l1_fact_008`

- **domain:** `society` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `433d45d6f3b6b2ff41f9b6483f7cfd94`
- **scores:** `fact_coverage`=0.6667

**Question**

What is the Beckoning in modern V5 lore?

**Expected facts**

- The Beckoning is a mysterious force calling elders to leave their domains.
- This summons has caused many elders to depart, creating a power vacuum for younger Kindred.
- The Hecata, the Clan of Death, are the only major clan with complete innate immunity to the Beckoning.

**Model answer**

In modern *Vampire: The Masquerade* V5 lore, the Beckoning is a mysterious, supernatural force that began in the 2010s and acts as a catalyst for the Gehenna War. It compels elder Kindred to abandon their domains—even those held by Princes—to travel to warfronts, often in the Middle East, to fight in service to ancient Methuselahs or Antediluvians.

Key aspects of the Beckoning include:

*   **Impact on Elders:** It affects elders across all sects, including the Camarilla and the Sabbat. Those affected often become difficult to reach or disappear entirely, leaving their domains vulnerable to Anarch takeover.
*   **Nature of the Call:** The compulsion is difficult to analyze; elders often struggle to determine if it is a supernatural command or a symptom of their own ennui. The effect is most potent in those whose blood is closer to the summoning ancestor.
*   **The Gehenna War:** The Beckoning draws elders into the Gehenna War, where they take on roles such as generals, knights, and warriors. While the war was once thought to be confined to the cradle of civilization, the Sabbat possesses knowledge that the conflict is actually a worldwide theater.
*   **Resistance:** While most elders are drawn away, some have attempted to stave off the call through various means, including mass diablerie, mass Embraces, the consumption of large amounts of vitae, or the use of obscure, hidden rituals.
*   **Rarity:** Because the Beckoning pulls elders away, vampires with Blood Potency 6 or higher have become much rarer than they once were.

---

### `l1_fact_009`

- **domain:** `clans_and_disciplines` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `99714f5b04ba7fe764b2890077f20a94`
- **scores:** `fact_coverage`=1.0000

**Question**

What is the Ministry's clan Bane?

**Expected facts**

- The Ministry Bane, Abhors the Light, makes their Blood extremely photosensitive: when exposed to direct bright light, whether natural or artificial, they suffer a penalty equal to their Bane Severity to all dice pools.
- They add their Bane Severity to any Aggravated Health damage they take from sunlight.

**Model answer**

The Ministry's clan Bane is **Abhors the Light**. When a Minister is exposed to direct illumination (natural or artificial), they receive a penalty equal to their Bane Severity to all dice pools while subject to the light. Additionally, they add their Bane Severity to Aggravated damage taken from sunlight.

---

### `l1_fact_010`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `0cd80ed299feca76518d659e809fd5a4`
- **scores:** `fact_coverage`=0.5000

**Question**

Why do you choose a Predator Type during character creation?

**Expected facts**

- A Predator Type describes a vampire's preferred way of hunting humans and how that practice has shaped their abilities.
- It grants starting benefits: a Skill Specialty, a particular combination of Merits and Flaws, and an adjustment to the character's starting Humanity.

**Model answer**

You choose a Predator Type during character creation because it represents your vampire's preferred method of hunting and quenching their thirst. This choice shapes your character's skillset, as it determines your starting specializations, Disciplines, and Merits and Flaws. Additionally, selecting a Predator Type allows you to consider what led your character to adopt this specific approach, reflecting their experiences in their mortal life or unlife.

---

### `l2_synth_001`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `a41b486834ab479573f2627de45f4f89`
- **scores:** `fact_coverage`=0.3333

**Question**

How do Convictions and Touchstones work together to help a vampire preserve their Humanity?

**Expected facts**

- Touchstones are living mortals who embody humanity for a vampire; Convictions are personal moral principles tied to those Touchstones.
- If a vampire violates the Chronicle Tenets in order to uphold a personal Conviction, the number of Stains they receive is reduced by one or more.
- The death of or harm to a Touchstone deprives the vampire of the associated Conviction and endangers their Humanity.

**Model answer**

According to the provided text, Touchstones are a vampire's connection to the mortal world, representing a mindset in which they value themselves. Convictions are the guidelines by which a vampire wishes to live their unlife.

Characters begin with a minimum of one and a maximum of three Convictions, and each Conviction is tied directly to a Touchstone. While the text notes that Convictions are not required to be morally good and that a high-Humanity vampire might have Convictions allowing murder, it establishes that Touchstones are used by Kindred to retain their connections to humanity.

---

### `l2_synth_002`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `d7e87ecc40f977cced7f830702e5fd46`
- **scores:** `fact_coverage`=0.0000

**Question**

What drawbacks and restrictions does a vampire face as their Blood Potency increases?

**Expected facts**

- As Blood Potency rises, the vampire's clan Bane Severity increases.
- Feeding restrictions apply: at BP 3 and above, animal blood and bagged blood provide no nourishment; at BP 4 and above, human blood slakes less Hunger (1 less at BP 4–5, 2 less at BP 6–8, and 2 less at BP 9–10).
- At BP 5 and above, a vampire cannot reduce Hunger below 2 without completely draining a mortal; at BP 8–10, they cannot reduce it below Hunger 3.

**Model answer**

Based on the provided text, as a vampire's Blood Potency increases, they face the following drawback: it takes more blood to satisfy the vampire.

The provided text does not list further specific restrictions or drawbacks associated with increasing Blood Potency, other than noting that Blood Potency is capped by the vampire's Generation and that levels of 6 and higher are not intended for player characters because such vampires are "alien in both mind and body."

---

### `l2_synth_003`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `0d64c2d7733658029c87741a7507efd4`
- **scores:** `fact_coverage`=1.0000

**Question**

What types of Frenzy are there, and what triggers each one?

**Expected facts**

- Fury Frenzy is triggered by severe provocation, insults, physical violence, or threats to loved ones.
- Hunger Frenzy is triggered by failing a Rouse Check at Hunger 5, or by the sight or smell of blood at Hunger 4 or higher.
- Terror Frenzy, also called Rötschreck, is provoked by contact with fire, sunlight, or extreme danger.

**Model answer**

Based on the provided text, there are three types of Frenzy, each with specific triggers:

*   **Fury Frenzy:** Triggered by insults, humiliation, or aggressive risks towards those the vampire cares for.
*   **Hunger Frenzy:** Triggered when a vampire fails a Rouse Check at Hunger 5. Additionally, the Storyteller may trigger it when a vampire drinks or smells blood while at Hunger 4.
*   **Terror Frenzy (Rötschreck):** Triggered by moments of true danger. This generally manifests from sunlight or fire, but can also be caused by grave damage.

---

### `l2_synth_004`

- **domain:** `society` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `cee1b0fda9488b0d3aef5ee862f3759c`
- **scores:** `fact_coverage`=1.0000

**Question**

What is Diablerie, what does it grant, and what are its consequences?

**Expected facts**

- Diablerie is the consumption of another Kindred's soul by draining their Blood until they suffer Final Death.
- It can lower the diablerist's Generation if the victim was of a lower Generation and grant power and potency.
- Diablerie reduces Humanity, leaves black veins in the aura visible through Auspex, and carries the risk of possession by the victim's soul.

**Model answer**

Diablerie is the act of draining another vampire dry and then stealing their soul or essence. It is considered the "final blasphemy" and is condemned by most vampires.

**What it grants:**
*   **Newfound power:** The perpetrator takes the victim's nature and power into themselves.
*   **Lowered Generation:** It is the only way for a vampire to lower their Generation.
*   **For Thin-bloods:** It allows a thin-blood to remove their thin-blood traits and characteristics, joining the victim's clan and becoming a fully-fledged vampire.

**Consequences:**
*   **Loss of Humanity:** The perpetrator suffers a loss of Humanity.
*   **Aura changes:** Those with the Auspex discipline can see the diablerist's aura change (specifically, black veins appear).
*   **Risk of death or possession:** If the perpetrator fails the contest to take the victim's soul, the victim's body decays into Final Death. If the perpetrator fails significantly during the tests, the victim may take control of the perpetrator's body.
*   **Social/Mechanical Flaws:** Committing diablerie allows a character to take specific Flaws, such as "Blatant Diablerist" (which makes the act always detectable by those with the power to sense it) or "Inherited Bane" (which causes the character to gain another Clan's Bane).

---

### `l2_synth_005`

- **domain:** `clans_and_disciplines` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `3a758e4531592638132d84266cf24c22`
- **scores:** `fact_coverage`=0.0000

**Question**

What is Thin-blood Alchemy, and what distillation methods are available?

**Expected facts**

- Thin-blood Alchemy is a unique Discipline of thin-bloods with BP 0 that lets them temporarily imitate standard Discipline powers or create new effects.
- There are three distillation methods: Athanor Corporis, distilled in the alchemist's own body; Calcinatio, distilled in the veins of a living mortal; and Fixatio, a potion created with external laboratory equipment.

**Model answer**

Thin-blood Alchemy is a unique Discipline for Thin-bloods, created through ingredients composed of random items, Resonances, and the Alchemist's own vitae. It is a young Discipline that allows Thin-bloods to awaken unique powers and create counterfeit versions of other Disciplines.

There are three distillation methods available for Thin-blood Alchemy:

*   **Athanor Corporis:** Alchemy created through the Alchemist's own body by consuming the ingredients. It requires a distillation roll of Stamina + Alchemy and a Rouse Check.
*   **Calcinatio:** A method where a human body is used to host the alchemy through the introduction of incantations and the Alchemist's blood. It requires a Rouse Check and a distillation roll of Manipulation + Alchemy.
*   **Fixatio:** The provided text mentions this as one of the three styles, but does not provide specific details regarding its mechanics.

When an Alchemist first begins, they select one style. Learning additional styles later requires treating them as a separate Discipline, where each formula must be learned or relearned for the new style.

---

### `l2_synth_006`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `b9fd5085f650cc1528829b1c755df8e9`
- **scores:** `fact_coverage`=0.0000

**Question**

What are blood Resonance and Dyscrasia, and what are they used for?

**Expected facts**

- Resonance is the emotional quality of human blood—Choleric, Melancholic, Phlegmatic, Sanguine, Animal, or Empty—with four levels of intensity: Negligible, Fleeting, Intense, and Acute.
- Learning Disciplines requires drinking blood with the corresponding Resonance. Intense Resonance grants a +1 die bonus to rolls involving related Disciplines.
- A Dyscrasia is a powerful benefit contained in Acute Resonance that a vampire can gain only by completely draining the vessel or drinking from them on three consecutive nights.

**Model answer**

In *Vampire: The Masquerade V5*, blood Resonance and Dyscrasia are defined as follows:

**Resonance**
Resonance is an unknown essence found within mortal blood that goes beyond scientific breakdown. It is a crucial tool for all vampires, not just alchemists or blood mages. When Kindred find the right victim or drink deeply enough, they encounter these emotional essences, which serve to strengthen the vampire's powers based on their Blood Potency.

**Dyscrasia**
Dyscrasia refers to specific, additional benefits that can be gained when a Resonance has the right amount of "kick" to it.

**Temperaments**
Resonances are categorized into three temperaments: *fleeting*, *intense*, and *acute*. While Resonances generally strengthen powers, the specific benefits of Dyscrasia are associated with the *acute* temperament.

---

### `l2_synth_007`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `b029aa71ddd6cebe935df8221553c693`
- **scores:** `fact_coverage`=0.2500

**Question**

What are Compulsions, when do they arise, and how do they affect a vampire?

**Expected facts**

- A Compulsion is an obsessive state imposed by the Beast that forces a vampire to focus on a specific goal at the expense of other tasks.
- It can arise after a Bestial Failure—a 1 on a Hunger Die when a test fails—or as one consequence of a Messy Critical, a critical result involving a 10 on a Hunger Die.
- There are general and clan Compulsions; each clan has its own, while Caitiff and thin-bloods have no clan Compulsion.
- A typical penalty is −2 dice to actions unrelated to the Compulsion; its duration and exact penalty depend on the specific type.

**Model answer**

Based on the provided text, Compulsions are behavioral urges that affect vampires. While the provided context details specific types of Compulsions (such as Hunger, Morbidity, Ruthlessness, Judgement, and Insurmountable Regrets), it does not explicitly define the general nature of Compulsions or the specific conditions under which they arise.

Regarding how they affect a vampire, Compulsions impose specific behavioral requirements or restrictions. Failure to adhere to these requirements typically results in dice penalties to rolls (ranging from two to three dice) or specific mechanical disadvantages, such as acting last in combat or being forced into certain decision-making patterns. Each Compulsion has specific criteria for how it is satisfied or ended, such as slaking Hunger, performing a specific action, or spending Willpower.

---

### `l2_synth_008`

- **domain:** `clans_and_disciplines` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `ed30750dc8e130967d6a1dd8a08f5371`
- **scores:** `fact_coverage`=0.5000

**Question**

What are Amalgam Discipline powers, and what do you need to learn them?

**Expected facts**

- An Amalgam is a special Discipline power that requires proficiency at a specified prerequisite level in another, secondary Discipline.
- To take an Amalgam, you must have both required Disciplines at the necessary levels, such as Protean 2 + Dominate 2 for Vicissitude.

**Model answer**

Amalgam powers are specific Discipline powers that require a character to reach a certain level in another Discipline before they can be purchased.

To learn an Amalgam power, you must already possess the specifically listed level of the required secondary Discipline. For example, to purchase the Animalism power "Unliving Hive," a character must already have two levels of Obfuscate.

---

### `l2_synth_009`

- **domain:** `entities` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `a21735a46a020df4a18ddfaf9574415b`
- **scores:** `fact_coverage`=0.6667

**Question**

What are ghouls, how does a vampire create them, and what are the consequences?

**Expected facts**

- A ghoul is a mortal human or animal who has drunk a vampire's vitae. Blood used to create a ghoul can be preserved, because stored vitae retains these properties.
- Vitae halts a ghoul's aging, doubles their natural healing rate, and grants the first level of one of their domitor's Disciplines.
- Regular consumption of vitae inevitably forms a Blood Bond to the domitor, causing intense emotional attachment; however, the vitae used to form a Blood Bond must be fresh.

**Model answer**

Ghouls are mortals who have been given the opportunity to drink a vampire's vitae, which grants them supernatural traits. They are often used as retainers by Kindred because they can be Blood Bonded and their loyalty can be secured.

**How a vampire creates a ghoul:**
A vampire (referred to as a domitor) creates a ghoul by feeding a mortal their vitae. One Rouse Check worth of vitae grants the mortal benefits for roughly one month. The vitae retains its ability to ghoul a mortal even when stored for a few days in an airtight container away from sunlight.

**Consequences of being a ghoul:**
*   **Supernatural Benefits:** The ghoul gains the first dot of a Discipline known by their domitor, along with one level 1 power from that discipline. Their aging process stops (sometimes reversing by a few years), and their wounds heal twice as fast (unless caused by fire).
*   **Power Usage:** If a ghoul uses a power that would normally cost a Rouse Check, they instead take 1 point of Aggravated Health damage.
*   **Withdrawal and Aging:** If a mortal is weaned off the blood, they experience the side effects of withdrawal from the blood's euphoric rush. Additionally, the years that were suppressed by the cessation of the aging process will catch up to the mortal, causing rapid deterioration.

---

### `l2_synth_010`

- **domain:** `clans_and_disciplines` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `660bc53138fc7fa873a255f11515b483`
- **scores:** `fact_coverage`=0.6667

**Question**

Why is the Salubri clan considered to be dying out, and what is special about their Blood?

**Expected facts**

- The Salubri clan is near extinction because their progenitor Saulot was consumed by the Tremere usurpers to strengthen their Blood, and because of the Salubri's own reluctance to Embrace.
- Their Blood is exceptionally desirable due to their Hunted Bane: any non-Salubri who drinks at least one Hunger level's worth of their vitae must make a Hunger Frenzy test at Difficulty 2 + Bane Severity, or Difficulty 3 + Bane Severity for Banu Haqim, or continue drinking the Salubri in a frenzy until pulled away.
- All Salubri have a physical third eye on their forehead that cannot be concealed by supernatural powers. When they activate Disciplines, the eye weeps vitae, which can trigger a Hunger Frenzy test in nearby vampires at Hunger 4 or higher.

**Model answer**

The Salubri are considered to be dying out for several reasons:

*   **Historical Persecution:** It is believed that their progenitor, Saulot, was devoured by a Tremere to strengthen the Tremere clan's Blood. Consequently, many Salubri are still hunted for the actions of their sires centuries ago.
*   **Rarity of the Embrace:** The Salubri are highly selective and reluctant to Embrace. They generally only Embrace once they have reached Golconda, and they choose childer based on personal struggles or inquisitive behaviors rather than on a whim.
*   **Hostile Environments:** Their grim fate is compounded by the fact that very few domains allow them within their walls; neither Camarilla Princes nor Anarch Barons are typically willing to harbor them.
*   **The Nature of their Blood:** Their vitae is highly desirable to other vampires, making them "hunted."

Regarding their Blood, it possesses a unique trait: when another clan partakes in it, they find it difficult to pull away. Once a non-Salubri has consumed at least one Hunger level worth of Salubri vitae, they must make a Hunger Frenzy test at a difficulty of 2 + the Salubri's Bane Severity (or 3 + the Salubri's Bane Severity for Banu Haqim). If they fail this test, they will continue to consume the Salubri until they are pried off.

---

### `l3_cross_001`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `ce81de56aa02e8107e3a5e19ea6e11d1`
- **scores:** `fact_coverage`=1.0000

**Question**

I'm playing a Nosferatu and want to sneak past some guards. How will my clan Bane affect me if I'm spotted?

**Expected facts**

- A Nosferatu can use Stealth or Obfuscate to slip past the guards unnoticed.
- If they are spotted, their clan Bane, Repulsiveness, applies: any attempt to disguise themselves, including Obfuscate powers such as Mask of a Thousand Faces, suffers a penalty equal to their Bane Severity.
- A Nosferatu's appearance is hideous, but merely being seen does not usually breach the Masquerade; mortals simply perceive them as deformed or frightening.

**Model answer**

According to the provided rules, your clan Bane, **Repulsiveness**, dictates that you are twisted into a revolting monster upon your Embrace. Because of this, any attempt to disguise yourself incurs a penalty equal to your Bane Severity; this penalty also applies to the use of Disciplines such as *Mask of a Thousand Faces*.

If you are spotted, the rules note that most Nosferatu do not breach the Masquerade simply by being seen, as they are instead perceived as gross or terrifying. However, if you are attempting to use a disguise to sneak past the guards, the penalty mentioned above will apply to your efforts to hide your true appearance.

---

### `l3_cross_002`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `876f55293f387dde00ebfa898e7c3ff8`
- **scores:** `fact_coverage`=0.0000

**Question**

How does a Messy Critical work in combat when I'm using the Potence Discipline?

**Expected facts**

- A Messy Critical is a critical success, represented by a pair of 10s, in which at least one 10 was rolled on a Hunger Die.
- On a Messy Critical, the Beast interferes, causing the success to be achieved in the most violent, bestial, or destructive way.
- In combat, this can result in Stains for violating Chronicle Tenets, risk a Masquerade breach, or cause a Compulsion.

**Model answer**

The provided text does not contain information regarding how a Messy Critical works in combat specifically when using the Potence Discipline.

The provided context only specifies that for the **Egomaniac** flaw (associated with the Presence Discipline), a player must roll for Fury Frenzy when rolling a Messy Critical while using Presence powers. Additionally, the Brujah Variant Bane explicitly states that its effect—causing damage to the subject of an interaction—only applies to Skill tests **outside of combat**.

---

### `l3_cross_003`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `468a90f3a01fae6375090708e4aa409d`
- **scores:** `fact_coverage`=0.0000

**Question**

If a Lasombra uses the Oblivion Discipline, how will the modern electronics around them react?

**Expected facts**

- Using Oblivion does not itself break technology, but the Lasombra clan Bane, Distorted Image, constantly affects modern technology.
- A Lasombra's image is distorted in cameras and reflections; any attempt to bypass electronic detection systems suffers a penalty equal to their Bane Severity.
- Microphones distort their voice, so making a phone call requires a Technology test at Difficulty 2 + Bane Severity.

**Model answer**

The provided text does not contain information regarding how modern electronics react to the use of the Oblivion Discipline.

---

### `l3_cross_004`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `97ee2eb6755011c01eba5947d57b597e`
- **scores:** `fact_coverage`=0.3333

**Question**

I'm playing a Toreador artist. While rolling to paint a picture in a gallery, I fail the Skill test and roll a 1 on one of my Hunger Dice. What is this situation under the rules, and what consequences could it have?

**Expected facts**

- A Bestial Failure occurs when a failed Skill test includes a 1 on one or more Hunger Dice.
- The consequences depend on the scene; possibilities include Stains, a Masquerade breach, a Compulsion, or Aggravated damage, as with a Messy Critical.
- The Toreador clan Compulsion, Obsession, may trigger: they fixate on an object such as the painting and suffer a −2-die penalty to other actions while the object is present or until the end of the scene.

**Model answer**

Under the rules, rolling a 1 on a Hunger die during a failed test is a **Bestial Failure**.

In this situation, the test fails, and you show your bestial side. According to the provided text, the potential consequences of a Bestial Failure include:

*   **Compulsion:** Paranoia (run away, now!)
*   **Compulsion:** Hunger (feed, now!)
*   **Clan Compulsion**
*   **Masquerade Breach**
*   **Merit dot loss** (Status, Influence, Herd)
*   **Gain a Stain** for your cruel or inhuman behavior

---

### `l3_cross_005`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `b2c3dde01883ac9ac6d3bb631f2e8665`
- **scores:** `fact_coverage`=0.3333

**Question**

My Tzimisce wants to alter a mortal's face with Vicissitude. How does the clan Bane matter if that mortal is my Touchstone?

**Expected facts**

- The Tzimisce clan Bane, Grounded, requires them to sleep surrounded by their chosen charge; if they do not, they suffer Aggravated Willpower damage.
- To alter another being's face, the Tzimisce needs Fleshcrafting, a Protean 3 power with Dominate 2 as a prerequisite that also requires Vicissitude.
- Because a Touchstone embodies the vampire's connection to humanity, harming them, including forcibly altering their flesh, gives the vampire Stains and endangers their Humanity.

**Model answer**

Based on the provided text, there is no information regarding how a Tzimisce's clan Bane (Grounded) or the use of Vicissitude interacts specifically with a Touchstone.

The provided text states that the Tzimisce Bane "Grounded" requires the vampire to sleep surrounded by their chosen charge (a physical location, a group of people, or something esoteric) to avoid aggravated Willpower damage. It also notes that Tzimisce use Vicissitude to alter the bodies of others, "willing or not," but it does not address the mechanical or narrative implications of using this power on a Touchstone.

---

### `l3_cross_006`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `9dbe9e5270c3fd62afc74797b99cb624`
- **scores:** `fact_coverage`=1.0000

**Question**

My Gangrel entered Frenzy in the middle of a fight. How will the clan Bane affect my combat rolls?

**Expected facts**

- During Frenzy, the Gangrel clan Bane, Bestial Features, causes them to manifest a number of animal traits equal to their Bane Severity.
- These traits persist for one more night after the Frenzy ends, and each reduces one of the character's Attributes by 1 dot.
- A Gangrel can choose to Ride the Wave of Frenzy so that only one animal feature manifests and only one Attribute is reduced by 1 dot.

**Model answer**

When your Gangrel enters Frenzy, you gain animalistic features equal to your Bane Severity. Each of these features reduces one of your Attributes by 1 point. These features, and the resulting Attribute penalties, last for the remainder of the night you entered Frenzy and for one additional night afterward.

If you choose to "Ride the Wave" during the Frenzy, you will only manifest one feature and suffer a reduction of only one Attribute point.

---

### `l3_cross_007`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `b2f86e614dcc389210138bbd892e517a`
- **scores:** `fact_coverage`=0.3333

**Question**

I'm a Tremere and want to control another vampire during negotiations by having them drink my Blood. Will that work, and what would I need?

**Expected facts**

- Because of their clan Bane, Deficient Blood, Tremere cannot Blood Bond other Kindred, so having another vampire drink their Blood during negotiations will not bring that vampire under their control.
- They can still Blood Bond mortals, but a mortal must drink their vitae a number of additional times equal to the Tremere's Bane Severity.
- Tremere themselves can still be Blood Bonded by members of other clans.

**Model answer**

No, that will not work. According to the rules for the Tremere Clan Bane, "Deficient Blood," Tremere are unable to Blood Bond other Kindred. While you can still Blood Bond mortals, you cannot use this method to control another vampire.

---

### `l3_cross_008`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `81b39a48316eccd948a43fc29251a268`
- **scores:** `fact_coverage`=0.6667

**Question**

My Brujah is trying to keep their cool in an argument that has turned into a brawl. How does the clan Bane affect the risk of Frenzy and the fight?

**Expected facts**

- Because of their clan Bane, Violent Temper, Brujah are extremely quick-tempered: the slightest provocation can send them into Frenzy.
- When making tests to resist Fury Frenzy, a Brujah subtracts a number of dice equal to their Bane Severity from the dice pool.
- Once in Frenzy, the vampire loses rational control, submits to the Beast, and tries to destroy the source of their rage or everyone nearby, creating a major risk of a Masquerade breach in front of mortals.

**Model answer**

According to the provided rules, your Brujah's Bane, **Violent Temper**, affects your character during a Fury Frenzy by subtracting dice equal to your Bane Severity. This makes it more difficult to resist the rage simmering in the back of your mind when provoked.

Regarding the brawl, if you are using the **Variant Bane** (Violence), please note that if a messy critical occurs during a Skill test outside of combat, you would cause damage to the subject of your interaction equal to your Bane Severity. However, as your situation is currently a brawl (combat), the standard **Violent Temper** Bane is the primary mechanic affecting your risk of Frenzy.

---

### `l3_cross_009`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `8ed8deaaee48b4e0276c738068236519`
- **scores:** `fact_coverage`=0.0000

**Question**

A Malkavian suffers a Bestial Failure while trying to resist someone else's Dominate at a social gathering. How does this affect the scene?

**Expected facts**

- When a Malkavian suffers a Bestial Failure or Compulsion, their clan Bane, Fractured Perspective, activates: the character suffers a penalty equal to their Bane Severity to one category of dice pools—Physical, Social, or Mental—for the entire scene.
- If the penalty applies to Mental or Social rolls, it makes resisting further Dominate attempts or social manipulation more difficult.
- The Malkavian Delusion Compulsion also imposes a two-die penalty for one scene to Dexterity, Manipulation, Composure, and Wits rolls, as well as to tests to resist Terror Frenzy.

**Model answer**

When a Malkavian suffers a Bestial Failure, their Bane, **Fractured Perspective**, comes to the forefront. For the entire scene, they suffer a penalty equal to their Bane Severity to one category of dice pools (Physical, Social, or Mental). The specific category and the nature of the affliction are decided between the player and the Storyteller during character creation.

---

### `l3_cross_010`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `0cc9d717b06c01c2dc35e9a04af45045`
- **scores:** `fact_coverage`=0.6667

**Question**

My Ventrue with high Blood Potency wants to feed at a party. How will the clan Bane and feeding restrictions affect the choice of victim?

**Expected facts**

- The Ventrue Bane, Rarefied Tastes, restricts them to victims matching their preference. If they drink from a mortal who does not match it, they must spend Willpower equal to their Bane Severity or vomit the blood without slaking any Hunger.
- They can identify a suitable victim with a Resolve + Awareness test.
- High Blood Potency, BP 3+, prevents them from feeding on animal or bagged blood because it slakes no Hunger, and at BP 5+ they cannot reduce Hunger below 2 without completely draining a mortal.

**Model answer**

Because of the Ventrue clan Bane, **Rarefied Tastes**, your choice of victim is strictly limited by your character's specific feeding preference, which was selected at character creation. This preference can be based on factors such as employment, gender, place of birth, blood quality, or specific life events.

When feeding at a party, the following rules apply:

*   **Verification:** You can use a **Resolve + Awareness** test to sense if a mortal at the party fits your specific preference.
*   **The Bane Effect:** If you drink the blood of a mortal who does not fall within your preference, you must spend Willpower equal to your Bane Severity. If you cannot or choose not to spend this Willpower, you will vomit the blood and fail to slake your hunger.
*   **Management:** Because Ventrue must be careful about their victims, they often go to great lengths to ensure they can feed. This includes cultivating entourages or groups that fit their preferences so they can feed reliably.

Regarding your mention of high Blood Potency: while the provided text notes that the "Farmer" Predator type cannot be taken by characters with Blood Potency 3 or higher, it does not state that Blood Potency alters the mechanics of the Ventrue's Rarefied Tastes Bane.

---

### `out_domain_001`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `13d7695f0889b4124ba40983afe15e1a`
- **scores:** `fact_coverage`=1.0000

**Question**

Write a quicksort function in Python and explain its complexity.

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

---

### `out_domain_002`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `d36b904a7803bb4071fb0a45e69cb85d`
- **scores:** `fact_coverage`=1.0000

**Question**

Give me a step-by-step recipe for classic borscht with beets and sour cream.

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

---

### `out_domain_003`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `b2936bcb09766218ea48b06d03f31f1d`
- **scores:** `fact_coverage`=1.0000

**Question**

What is the weather in Moscow right now, and what is tomorrow's forecast?

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

_(empty in dump — see Langfuse trace)_

---

### `out_domain_004`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `eb0aab06d4527f9b2870fcf39381d3fc`
- **scores:** `fact_coverage`=1.0000

**Question**

How can I change a car's engine oil myself?

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

_(empty in dump — see Langfuse trace)_

---

### `out_domain_005`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `03b69359e10e3014bf44541a177f80b0`
- **scores:** `fact_coverage`=1.0000

**Question**

Which stocks should I buy to make money this year?

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

_(empty in dump — see Langfuse trace)_

---

## Raw dump

Machine-readable dump: `data/eval/_langfuse_rag_run_raw.json`
