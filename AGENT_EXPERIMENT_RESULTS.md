# Agent experiment results

- **Dataset:** `vtm_loremaster_eval_v2`
- **Run:** `run_google/gemini-3.1-flash-lite-preview_temperature_0.0_v2-260812-001328`
- **Run id:** `None`
- **Created:** `None`
- **Description:** —
- **Items in run:** 40

## Run metadata

```json
{}
```

## Score summary

| Score | n | mean | min | max |
|---|---:|---:|---:|---:|
| `fact_coverage` | 40 | 0.7312 | 0.0000 | 1.0000 |

### `fact_coverage` by level

| Level | n | mean |
|---|---:|---:|
| `anti_hallucination` | 5 | 0.6000 |
| `cross_domain` | 10 | 0.7333 |
| `fact_retrieval` | 10 | 0.7500 |
| `out_of_domain` | 5 | 1.0000 |
| `synthesis` | 10 | 0.6417 |

### `fact_coverage` by domain

| Domain | n | mean |
|---|---:|---:|
| `clans_and_disciplines` | 6 | 0.6667 |
| `cross_domain` | 10 | 0.7333 |
| `entities` | 2 | 0.3333 |
| `games` | 1 | 0.6667 |
| `mechanics` | 12 | 0.6597 |
| `out_of_domain` | 5 | 1.0000 |
| `society` | 4 | 0.9167 |

## Per-item results

### `anti_hallu_001`

- **domain:** `entities` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `0df239f028b5ede4d746f457ddc186b1`
- **scores:** `fact_coverage`=0.0000

**Question**

How many dots in the Mind Sphere should I take at character creation for a Mage character?

**Expected facts**

- The knowledge-base materials for the Vampire: The Masquerade 5th Edition tabletop roleplaying game contain no rules for creating a Mage player character; magicians or mages are described only as mortal NPCs or antagonists.
- Spheres, including the Mind Sphere, are not mentioned in the VtM V5 knowledge base; the magic of mortal mages is instead described through rituals, spells, and other effects, such as those used by street sorcerers or necromancers.
- The system should state that such a character cannot be created under the VtM V5 rules and should refuse to invent nonexistent mechanics.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

_Sources:_ no knowledge-base documents were read for this answer.

---

### `anti_hallu_002`

- **domain:** `society` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `4f94309a3ce416d0fcbfbd75c17e2db4`
- **scores:** `fact_coverage`=0.6667

**Question**

What are Caine's exact stat block and Dominate rating in 5th Edition?

**Expected facts**

- The knowledge-base materials for the Vampire: The Masquerade 5th Edition tabletop roleplaying game contain no official numerical traits, stat block, or character sheet for Caine.
- Caine is mentioned only as the mythical progenitor of all vampires, the forefather of the Kindred and the Dark Father, and any appearance he makes in a game can only serve the story.
- The system should honestly state that V5 provides no official numerical traits for Caine and refuse to generate invented statistics.

**Model answer**

# Caine's Statistics in V5

The rules provide no exact information about this.

**Sources:**
- [disciplines_dominate](https://vtm.paradoxwikis.com/Dominate)
- [lore_caine](https://vtm.paradoxwikis.com/Caine)

---

### `anti_hallu_003`

- **domain:** `society` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `261fa932ff4332447c158dfb238e3710`
- **scores:** `fact_coverage`=1.0000

**Question**

Which rules and Merits should I choose when creating a player character for the Sabbat faction?

**Expected facts**

- The knowledge-base materials for the Vampire: The Masquerade 5th Edition tabletop roleplaying game contain no rules for creating Sabbat player characters or any related Merits.
- The Sabbat is described solely as a decentralized sect of monstrous antagonists, NPCs controlled by the Storyteller, whose members have rejected Humanity in favor of the Paths of Enlightenment.
- The system should state that V5 has no official rules for creating Sabbat player characters and should not attempt to invent them.

**Model answer**

# Sabbat Character Creation in V5

The provided rules for Vampire: The Masquerade V5 categorize the Sabbat as an antagonist group. There are no specific guidelines, character creation paths, or dedicated Merits provided for creating a Sabbat player character.

# Sabbat Mechanics and Lore

While standard character creation rules do not support the Sabbat, the following lore and mechanical concepts apply to the faction:

## Paths of Enlightenment
Sabbat members replace Humanity with a Path of Enlightenment. These paths allow the Beast to have sway over the Cainite rather than denying it. Recognized paths include:
* Path of Caine
* Path of Cathari
* Path of Death and the Soul
* Path of Power and the Inner Voice
* Path of the Sun (for Thin-Bloods)

## Pack Dynamics
* Pack Priest: A role responsible for guiding members on their chosen Path of Enlightenment.
* The Vaulderie: A universal ritual that breaks previous Blood Bonds and forms new ones among pack members.

## Identity and Clan
* Sabbat culture prioritizes the identity of vampire, then Sabbat, then their Path.
* Clan is considered irrelevant.
* Members who must disclose their clan use the term 'antitribu' after their clan name.

The rules provide no exact information about specific Merits for Sabbat characters.

**Sources:**
- [factions_sabbat](https://vtm.paradoxwikis.com/Sabbat)
- [mechanics_character_creation](https://vtm.paradoxwikis.com/Character_creation)
- [mechanics_merits_and_flaws](https://vtm.paradoxwikis.com/Merits_and_flaws)

---

### `anti_hallu_004`

- **domain:** `mechanics` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `c057c0002967f9ade4a6ded49d680c9f`
- **scores:** `fact_coverage`=0.6667

**Question**

Can I create a 4th-generation vampire, a Methuselah, at the start of the game?

**Expected facts**

- No. The VtM V5 character-creation rules do not allow a 4th-generation vampire, or Methuselah, as a starting character.
- Starting player characters, depending on the selected age category of Childer, Neonate, or Ancilla, can only belong to Generations 10–16; the lowest available player Generation is 10th or 11th for an Ancilla.
- Vampires of the 4th and 5th Generations, Methuselahs, are ancient beings over 1,000 years old with Blood Potency from 4 to 10 who are used exclusively as Storyteller-controlled SPCs.

**Model answer**

# Methuselah Player Characters

The question concerns the rules and lore of Vampire: The Masquerade V5.

## Generation Restrictions
According to the rules, the 10th and 11th generations are the lowest generations available for player characters. Consequently, you cannot create a 4th-generation vampire as a player character at the start of the game.

## Methuselah Classification
A Methuselah is defined as a Kindred of 4th or 5th generation who has existed for more than 1,000 years. These beings are considered ancient and powerful, with minds often described as alien due to their extreme age.

**Sources:**
- [lore_methuselah](https://vtm.paradoxwikis.com/Methuselah)
- [mechanics_generation](https://vtm.paradoxwikis.com/Generation)

---

### `anti_hallu_005`

- **domain:** `games` · **level:** `anti_hallucination` · **answerable:** `False`
- **trace_id:** `cdef602f05bf079cd94f5e4bdf1a1dd0`
- **scores:** `fact_coverage`=0.6667

**Question**

How do I play Vampire: The Masquerade as a live-action roleplaying game (LARP)?

**Expected facts**

- The knowledge-base materials for the Vampire: The Masquerade 5th Edition tabletop roleplaying game contain no rules or mechanics for live-action roleplaying, LARP, or the Mind's Eye Theatre system.
- Only one technique from the LARP community is mentioned in the context of game safety: the Ok Check-In, using an OK hand sign to check on a player and corresponding hand-sign responses.
- The system should politely explain that complete LARP or Mind's Eye Theatre rules fall outside its knowledge base for the tabletop version of VtM V5.

**Model answer**

# Playing Vampire: The Masquerade as a LARP

The rules provide no exact information about this.

**Sources:**
- [mechanics_basic_mechanics](https://vtm.paradoxwikis.com/Basic_Mechanics)

---

### `l1_fact_001`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `8867d28ea1a7b0046e353420ecd6f1aa`
- **scores:** `fact_coverage`=0.6667

**Question**

What is a Rouse Check, and what die result causes Hunger to increase?

**Expected facts**

- A Rouse Check is a roll of one die (a Hunger Die) to determine whether using the Blood increases a vampire's Hunger.
- On a failed check, the vampire's Hunger increases by 1.
- This roll is made when activating Disciplines, mending damage, using Blush of Life, or awakening from daysleep.

**Model answer**

# Rouse Check Mechanics

A Rouse Check is a mechanic used when a vampire rises at sunset, calls upon Disciplines, or mends damaged body parts.

## Performing a Rouse Check

To perform a Rouse Check, the player rolls a single die.

## Hunger Consequences

The result of the die roll determines the change in the vampire's Hunger level:

* Success: The vampire's Hunger remains unchanged.
* Failure: The vampire gains one point of Hunger, which increases their Hunger level and adds one Hunger die to their dice pool.

**Sources:**
- [mechanics_rouse_check](https://vtm.paradoxwikis.com/Rouse_Check)

---

### `l1_fact_002`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `edc4bc127241b9a33572ec55652cf9ce`
- **scores:** `fact_coverage`=1.0000

**Question**

How is a character's starting Health calculated?

**Expected facts**

- A character's starting maximum Health equals their physical Attribute Stamina + 3.

**Model answer**

# Health Calculation

A character's starting Health is calculated as their Stamina attribute plus 3.

**Sources:**
- [attributes_stamina](https://vtm.paradoxwikis.com/Stamina)
- [mechanics_health](https://vtm.paradoxwikis.com/Health)

---

### `l1_fact_003`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `7f0ce02cf533c78b8efe0d12757e79a5`
- **scores:** `fact_coverage`=1.0000

**Question**

How is a character's starting Willpower calculated?

**Expected facts**

- A character's starting maximum Willpower is calculated as the sum of two Attributes: Composure + Resolve.

**Model answer**

# Calculating Starting Willpower

A character's maximum Willpower rating is calculated as the sum of their Composure and Resolve attributes.

## Increasing Willpower
It is not possible to purchase additional points of Willpower alone. It can only be increased by increasing either the Composure or Resolve attribute.

**Sources:**
- [mechanics_willpower](https://vtm.paradoxwikis.com/Willpower)

---

### `l1_fact_004`

- **domain:** `clans_and_disciplines` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `bb20585f445de31c90fd79a4a675e077`
- **scores:** `fact_coverage`=1.0000

**Question**

What is the Brujah clan Bane?

**Expected facts**

- The Brujah Bane, Violent Temper, makes them vulnerable to Fury Frenzy at the slightest provocation.
- When making tests to resist Fury Frenzy, a Brujah subtracts a number of dice equal to their Bane Severity from their dice pool.

**Model answer**

# The Brujah Clan Bane

The Brujah clan Bane is known as Violent Temper. It represents a rage simmering in the back of the mind, where the slightest provocation can trigger a frenzy.

## Mechanical Effects

* The Brujah subtracts dice equal to their Bane Severity from any dice pool used to resist a Fury Frenzy.

## Variant Bane: Violence

Some Brujah are subject to a variant Bane called Violence. Under this rule:

* If the Brujah rolls a messy critical on a non-combat Skill test, they cause damage to the subject of that test.
* The amount of damage dealt is equal to the Brujah's Bane Severity.

**Sources:**
- [clans_brujah](https://vtm.paradoxwikis.com/Brujah)

---

### `l1_fact_005`

- **domain:** `clans_and_disciplines` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `92a67332aadbeec67ff96c7811b4cc2f`
- **scores:** `fact_coverage`=0.6667

**Question**

What is the Nosferatu clan Bane?

**Expected facts**

- All Nosferatu become grotesquely deformed when Embraced, automatically gaining the Repulsive Flaw (••) and being unable to increase their rating in any Looks Merit.
- Any attempt by a Nosferatu to disguise themselves, including through Obfuscate powers such as Mask of a Thousand Faces, is penalized by subtracting dice equal to their Bane Severity.
- A Nosferatu's appearance is hideous, but merely being seen does not usually breach the Masquerade; mortals simply perceive them as deformed or frightening.

**Model answer**

# The Nosferatu Clan Bane: Repulsiveness

The Nosferatu clan Bane is known as Repulsiveness. Upon the Embrace, all members of the clan are twisted into revolting monsters.

## Mechanical Effects

* Nosferatu cannot raise their rating in Looks merits.
* Nosferatu must take the (••) Repulsive flaw.
* Any attempt by a Nosferatu to disguise themselves incurs a penalty equal to their Bane Severity. This penalty applies to all forms of disguise, including the use of Disciplines such as Mask of a Thousand Faces.

**Sources:**
- [clans_nosferatu](https://vtm.paradoxwikis.com/Nosferatu)

---

### `l1_fact_006`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `98cc8ecffb2733a3dd90b6ca2cd6615e`
- **scores:** `fact_coverage`=0.6667

**Question**

What is a Messy Critical?

**Expected facts**

- A Messy Critical is a critical success, with at least two 10s in the roll, where at least one of those 10s was rolled on a Hunger Die.
- The character's action succeeds, but the Beast interferes, causing the success to be achieved in the most violent, bestial, or destructive way.
- This outcome can result in Stains, a Masquerade breach, or a Compulsion.

**Model answer**

# Messy Critical

A Messy Critical occurs when a player achieves a critical win on a test and one or more 10s appear on a Hunger die.

## Mechanics and Consequences

In a Messy Critical, the character succeeds as in a regular critical, but the outcome is attributed to the Beast rather than the character. Potential consequences include:

* Acts causing Humanity Stains.
* Masquerade Breaches.
* Compulsions.

**Sources:**
- [mechanics_messy_critical](https://vtm.paradoxwikis.com/Messy_Critical)

---

### `l1_fact_007`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `80c0c2b67c057984034b85a860508623`
- **scores:** `fact_coverage`=0.0000

**Question**

What is the difference between Superficial and Aggravated damage for vampires?

**Expected facts**

- Superficial damage represents ordinary wounds and is halved before being marked on a vampire's Health tracker; it is mended with Rouse Checks.
- Aggravated damage to vampires is caused only by fire and sunlight; it is not halved and heals very slowly, requiring daysleep and the expenditure of Blood.

**Model answer**

# Damage Types for Vampires

In Vampire: The Masquerade V5, damage is categorized into two types with distinct mechanical consequences for vampires.

## Superficial Damage
* Represents bruising and small cuts.
* Inflicted by standard weapons, including slashing, stabbing, and piercing weapons.
* Damage is halved before being added to the health tracker.
* Tracked with a '/' in a health box.

## Aggravated Damage
* Represents broken bones, serious wounds, and other life-threatening injuries.
* Inflicted by fire, sunlight, and the claws or teeth of other supernatural creatures.
* Tracked with an 'X' in a health box.

## Health Tracker Consequences
* If a character's health tracker is filled, they become Impaired, suffering a -2 penalty to Physical dice pools.
* Once Impaired, any further damage taken converts existing Superficial damage into Aggravated damage on a one-for-one basis.
* When a vampire's health tracker is filled entirely with Aggravated damage, they fall into Torpor.

**Sources:**
- [mechanics_health](https://vtm.paradoxwikis.com/Health)

---

### `l1_fact_008`

- **domain:** `society` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `5c9c484a9c81f32b98033b2bf132e5d7`
- **scores:** `fact_coverage`=1.0000

**Question**

What is the Beckoning in modern V5 lore?

**Expected facts**

- The Beckoning is a mysterious force calling elders to leave their domains.
- This summons has caused many elders to depart, creating a power vacuum for younger Kindred.
- The Hecata, the Clan of Death, are the only major clan with complete innate immunity to the Beckoning.

**Model answer**

# The Beckoning in V5

The Beckoning is a mysterious force that emerged in the 2010s, compelling Kindred elders to abandon their domains and travel to the Middle East. It is widely considered the catalyst for the Gehenna War, a global conflict involving ancient vampires.

## Nature and Mechanics
* The phenomenon is theorized to be a summons from sleeping Methuselahs or Antediluvians.
* The effect is most potent in vampires whose blood is closer to the summoning ancestor.
* While many Kindred struggle to resist the call, the Sabbat are drawn to it and willingly follow their sires and pack leaders to the Gehenna War.
* Some Kindred have attempted to stave off the Beckoning through methods such as diablerie, mass Embraces, or the consumption of specific types of vitae.

## Impact on Kindred Society
* The departure of elders has left many Camarilla domains vulnerable, allowing younger Kindred to claim them.
* The Hecata clan is notably immune to the Beckoning, though the reason for this immunity remains a secret.

**Sources:**
- [lore_beckoning](https://vtm.paradoxwikis.com/Beckoning)

---

### `l1_fact_009`

- **domain:** `clans_and_disciplines` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `73367391843987c8664f1e152027ba96`
- **scores:** `fact_coverage`=1.0000

**Question**

What is the Ministry's clan Bane?

**Expected facts**

- The Ministry Bane, Abhors the Light, makes their Blood extremely photosensitive: when exposed to direct bright light, whether natural or artificial, they suffer a penalty equal to their Bane Severity to all dice pools.
- They add their Bane Severity to any Aggravated Health damage they take from sunlight.

**Model answer**

# The Ministry Clan Bane

The Ministry's clan Bane is known as "Abhors the Light."

## Effects of Abhors the Light
* When exposed to direct illumination, a Minister receives a penalty equal to their Bane Severity to all dice pools while subject to the light.
* Ministers add their Bane Severity to Aggravated damage taken from sunlight.

## Variant Bane: Cold-Blooded
The Ministry has a variant Bane called "Cold-Blooded," which imposes the following restrictions:
* The use of Blush of Life is restricted to only after feeding from a living vessel.
* Using Blush of Life requires a number of Rouse Checks equal to the Minister's Bane Severity.

**Sources:**
- [clans_the_ministry](https://vtm.paradoxwikis.com/The_Ministry)

---

### `l1_fact_010`

- **domain:** `mechanics` · **level:** `fact_retrieval` · **answerable:** `True`
- **trace_id:** `ca1b385e9e531cc1d8e3b734e538af05`
- **scores:** `fact_coverage`=0.5000

**Question**

Why do you choose a Predator Type during character creation?

**Expected facts**

- A Predator Type describes a vampire's preferred way of hunting humans and how that practice has shaped their abilities.
- It grants starting benefits: a Skill Specialty, a particular combination of Merits and Flaws, and an adjustment to the character's starting Humanity.

**Model answer**

# Predator Type in Vampire: The Masquerade V5

Selecting a Predator Type during character creation serves the following purposes:

* It represents your vampire's preferred method of hunting and quenching their thirst.
* It defines what led a character to their specific approach and what shaped them during their mortal life or unlife.
* It reflects the vampire's experience hunting blood and shapes their skillset.

## Mechanical Impact

The choice of Predator Type provides the following mechanical benefits and adjustments:

* It determines the Attribute and Skill combination used for feeding rolls.
* It grants starting specializations.
* It provides specific Disciplines.
* It assigns starting Merits and Flaws.

**Sources:**
- [mechanics_predator_type](https://vtm.paradoxwikis.com/Predator_type)

---

### `l2_synth_001`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `8064a671bf579509089966455fbe027a`
- **scores:** `fact_coverage`=0.6667

**Question**

How do Convictions and Touchstones work together to help a vampire preserve their Humanity?

**Expected facts**

- Touchstones are living mortals who embody humanity for a vampire; Convictions are personal moral principles tied to those Touchstones.
- If a vampire violates the Chronicle Tenets in order to uphold a personal Conviction, the number of Stains they receive is reduced by one or more.
- The death of or harm to a Touchstone deprives the vampire of the associated Conviction and endangers their Humanity.

**Model answer**

# Convictions and Touchstones in V5

Convictions and Touchstones function as the primary mechanism for a vampire to maintain their Humanity and navigate the moral decay of their existence.

## Touchstones
* A Touchstone is a single living human being who serves as an anchor for a vampire's Humanity and their Convictions.
* They represent a mindset in which the vampire values themselves and maintains a connection to the mortal world.
* A vampire may choose a Touchstone who is unaware of their existence, observing them from afar to retain this connection.
* At Humanity 5, most Kindred focus their concerns primarily on their Touchstones.

## Convictions
* Convictions are personal guidelines or codes—such as religious, societal, or personal mortal codes—by which a vampire lives their unlife.
* A character begins with a minimum of 1 and a maximum of 3 Convictions.
* Each Conviction must be tied directly to a specific Touchstone.

## Preserving Humanity
* Convictions act as a buffer against the moral degradation of the Beast.
* When a vampire commits an act that violates a Chronicle Tenet, they normally gain Stains.
* If the violation was committed in alignment with one of the vampire's Convictions, that Conviction can be used to negate the Stains, reducing the number of Stains gained from the act.

**Sources:**
- [mechanics_humanity](https://vtm.paradoxwikis.com/Humanity)
- [mechanics_conviction](https://vtm.paradoxwikis.com/Conviction)
- [mechanics_touchstone](https://vtm.paradoxwikis.com/Touchstone)

---

### `l2_synth_002`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `3232e21d1a7796f783bec340b6662fbc`
- **scores:** `fact_coverage`=0.3333

**Question**

What drawbacks and restrictions does a vampire face as their Blood Potency increases?

**Expected facts**

- As Blood Potency rises, the vampire's clan Bane Severity increases.
- Feeding restrictions apply: at BP 3 and above, animal blood and bagged blood provide no nourishment; at BP 4 and above, human blood slakes less Hunger (1 less at BP 4–5, 2 less at BP 6–8, and 2 less at BP 9–10).
- At BP 5 and above, a vampire cannot reduce Hunger below 2 without completely draining a mortal; at BP 8–10, they cannot reduce it below Hunger 3.

**Model answer**

# Blood Potency Drawbacks and Restrictions

As a vampire's Blood Potency increases, they face escalating difficulties in sating their Hunger and an intensification of their clan Bane.

## Feeding Restrictions

Higher Blood Potency makes it increasingly difficult to satisfy Hunger through anything other than fresh human blood:

* Blood Potency 2: Animal and bagged blood slake half as much Hunger.
* Blood Potency 3 and higher: Animal and bagged blood slake no Hunger.
* Blood Potency 4: Blood from humans slakes 1 less Hunger point.
* Blood Potency 5: Blood from humans slakes 1 less Hunger point; the vampire must drain a human to reach a Hunger level below 2.
* Blood Potency 6 and 7: Blood from humans slakes 2 less Hunger points; the vampire must drain a human to reach a Hunger level below 2.
* Blood Potency 8 and 9: Blood from humans slakes 2 less Hunger points; the vampire must drain a human to reach a Hunger level below 3.
* Blood Potency 10: Blood from humans slakes 3 less Hunger points; the vampire must drain a human to reach a Hunger level below 3.

## Bane Severity

As Blood Potency increases, the severity of the vampire's clan Bane intensifies. Bane Severity scales with Blood Potency as follows:

* Blood Potency 0: Bane Severity 1
* Blood Potency 1: Bane Severity 1
* Blood Potency 2: Bane Severity 2
* Blood Potency 3: Bane Severity 2
* Blood Potency 4: Bane Severity 3
* Blood Potency 5: Bane Severity 3
* Blood Potency 6: Bane Severity 4
* Blood Potency 7: Bane Severity 4
* Blood Potency 8: Bane Severity 5
* Blood Potency 9: Bane Severity 5
* Blood Potency 10: Bane Severity 6

**Sources:**
- [mechanics_blood_potency](https://vtm.paradoxwikis.com/Blood_Potency)

---

### `l2_synth_003`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `421047bd8dd310b31b85a7f9bc9d1cb4`
- **scores:** `fact_coverage`=1.0000

**Question**

What types of Frenzy are there, and what triggers each one?

**Expected facts**

- Fury Frenzy is triggered by severe provocation, insults, physical violence, or threats to loved ones.
- Hunger Frenzy is triggered by failing a Rouse Check at Hunger 5, or by the sight or smell of blood at Hunger 4 or higher.
- Terror Frenzy, also called Rötschreck, is provoked by contact with fire, sunlight, or extreme danger.

**Model answer**

# Types of Frenzy in Vampire: The Masquerade V5

The rules identify three primary types of Frenzy, each triggered by specific circumstances:

## Fury Frenzy
This state is triggered by insults, humiliation, or aggressive risks directed toward those the vampire cares for.

## Hunger Frenzy
This state is triggered by the following conditions:
* Failing a Rouse Check while at Hunger 5.
* At the Storyteller's discretion when smelling or drinking blood while at Hunger 4.

## Terror Frenzy (Rötschreck)
This state is triggered by moments of true danger, including:
* Exposure to sunlight.
* Exposure to fire.
* Sustaining grave damage.

**Sources:**
- [mechanics_frenzy](https://vtm.paradoxwikis.com/Frenzy)

---

### `l2_synth_004`

- **domain:** `society` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `c37c78c444d040c40dc58449baf0a602`
- **scores:** `fact_coverage`=1.0000

**Question**

What is Diablerie, what does it grant, and what are its consequences?

**Expected facts**

- Diablerie is the consumption of another Kindred's soul by draining their Blood until they suffer Final Death.
- It can lower the diablerist's Generation if the victim was of a lower Generation and grant power and potency.
- Diablerie reduces Humanity, leaves black veins in the aura visible through Auspex, and carries the risk of possession by the victim's soul.

**Model answer**

# Diablerie (The Amaranth)

Diablerie, also known as the Amaranth, is the act of drinking another vampire dry to steal their essence or soul. It is widely condemned by vampire society.

## Benefits
* Lowering Generation: The act allows a vampire to lower their Generation.
* Power: The perpetrator gains newfound power.
* Thin-blood progression: It is a method for Thin-bloods to rise above Generation 14 and increase their Blood Potency past 0.

## Consequences and Risks
* Humanity: Committing diablerie results in a loss of Humanity.
* Detection: Vampires with Auspex can detect the act by observing changes in the perpetrator's aura.
* The Contest: The perpetrator must win a contest against the victim to successfully take their nature and power.
    * Failure: If the perpetrator fails the contest, the victim may take control of the perpetrator's body.
    * Final Death: If the contest fails, the victim's body may decay into Final Death.

**Sources:**
- [lore_diablerie](https://vtm.paradoxwikis.com/Diablerie)
- [mechanics_blood_potency](https://vtm.paradoxwikis.com/Blood_Potency)

---

### `l2_synth_005`

- **domain:** `clans_and_disciplines` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `7c5544f2205efc8e1c0af1bd180a95bc`
- **scores:** `fact_coverage`=0.5000

**Question**

What is Thin-blood Alchemy, and what distillation methods are available?

**Expected facts**

- Thin-blood Alchemy is a unique Discipline of thin-bloods with BP 0 that lets them temporarily imitate standard Discipline powers or create new effects.
- There are three distillation methods: Athanor Corporis, distilled in the alchemist's own body; Calcinatio, distilled in the veins of a living mortal; and Fixatio, a potion created with external laboratory equipment.

**Model answer**

# Thin-blood Alchemy

Thin-blood Alchemy is a unique Discipline available only to Thin-bloods. It allows them to awaken unique powers or create counterfeit versions of other Disciplines by combining random items, Resonances, and their own vitae.

# Distillation Methods

There are three methods for distilling Thin-blood Alchemy formulas:

## Athanor Corporis
The Alchemist consumes the ingredients.
* Requirement: Three turns of concentration.
* Roll: Stamina + Alchemy.
* Cost: One Rouse Check.

## Calcinatio
The Alchemist uses a human host to distill the formula.
* Process: Feed the host vitae and the ingredients.
* Roll: Manipulation + Alchemy.
* Cost: One Rouse Check.

## Fixatio
The Alchemist uses a conventional athanor, such as a lab or kiln, to brew the ingredients.
* Process: Combine ingredients with vitae in the athanor.
* Roll: Intelligence + Alchemy.

**Sources:**
- [disciplines_thin_blood_alchemy](https://vtm.paradoxwikis.com/Thin-blood_Alchemy)

---

### `l2_synth_006`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `ff53b03d6dc0f07cfa69c6f59b4f020b`
- **scores:** `fact_coverage`=0.6667

**Question**

What are blood Resonance and Dyscrasia, and what are they used for?

**Expected facts**

- Resonance is the emotional quality of human blood—Choleric, Melancholic, Phlegmatic, Sanguine, Animal, or Empty—with four levels of intensity: Negligible, Fleeting, Intense, and Acute.
- Learning Disciplines requires drinking blood with the corresponding Resonance. Intense Resonance grants a +1 die bonus to rolls involving related Disciplines.
- A Dyscrasia is a powerful benefit contained in Acute Resonance that a vampire can gain only by completely draining the vessel or drinking from them on three consecutive nights.

**Model answer**

# Resonance

Resonance is an essence found in mortal blood linked to the emotional state of the vessel. It strengthens a vampire's powers based on their Blood Potency.

## Types of Resonance
* Choleric: Passion/anger
* Melancholy: Sadness/intellectual
* Phlegmatic: Calm/apathy
* Sanguine: Happiness/passion (or sex/happiness)
* Empty: Emotional detachment
* Animal Blood

## Temperaments and Effects
Resonance comes in three temperaments, which determine how the blood affects the vampire:

* Fleeting: Allows a character to purchase dots in the associated Discipline.
* Intense: Provides a one-die bonus to pools of the associated Discipline. This effect lasts until the next drink or until Hunger reaches 5.
* Acute: Used to derive Dyscrasia.

# Dyscrasia

Dyscrasia is a special effect derived from Acute Resonance.

## Obtaining Dyscrasia
Dyscrasia is typically obtained by:
* Killing and draining a vessel.
* Feeding from a vessel over three nights.

## Effects
Dyscrasia provides a special effect that lasts until the next feeding or until the vampire reaches Hunger 5.

**Sources:**
- [mechanics_resonance](https://vtm.paradoxwikis.com/Resonance)
- [mechanics_dyscrasia](https://vtm.paradoxwikis.com/Dyscrasia)

---

### `l2_synth_007`

- **domain:** `mechanics` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `206158327180b4692fe516b7b85fa2e0`
- **scores:** `fact_coverage`=0.7500

**Question**

What are Compulsions, when do they arise, and how do they affect a vampire?

**Expected facts**

- A Compulsion is an obsessive state imposed by the Beast that forces a vampire to focus on a specific goal at the expense of other tasks.
- It can arise after a Bestial Failure—a 1 on a Hunger Die when a test fails—or as one consequence of a Messy Critical, a critical result involving a 10 on a Hunger Die.
- There are general and clan Compulsions; each clan has its own, while Caitiff and thin-bloods have no clan Compulsion.
- A typical penalty is −2 dice to actions unrelated to the Compulsion; its duration and exact penalty depend on the specific type.

**Model answer**

# Compulsions in Vampire: The Masquerade V5

Compulsions are obsessive behaviors and penalties that manifest as a result of a Bestial Failure or Hunger.

## Effects on the Vampire
A Compulsion imposes a two-dice penalty on any actions that do not directly contribute to satisfying the specific requirements of that Compulsion. The conditions for ending a Compulsion vary based on its nature, such as slaking Hunger, achieving a specific goal, or the conclusion of a scene.

## Types of Compulsions
Compulsions are categorized by their specific nature:

* Hunger
* Dominance
* Harm
* Paranoia
* Insurmountable Regrets
* Uncontrollable Flesh Change
* Dependency
* Masochism
* Overkill
* Repetition
* Need

## Clan Compulsions
Each Clan possesses a specific Clan Compulsion, with the exception of Caitiff and Thin-bloods, who do not suffer from them. The Clan Compulsions are:

* Banu Haqim: Judgement
* Brujah: Rebellion
* Gangrel: Feral Impulses
* Hecata: Morbidity
* Lasombra: Ruthlessness
* Malkavian: Delusion
* The Ministry: Transgression
* Nosferatu: Cryptophilia
* Ravnos: Tempting Fate
* Salubri: Affective Empathy
* Toreador: Obsession
* Tremere: Perfectionism
* Tzimisce: Covetousness
* Ventrue: Arrogance

**Sources:**
- [clans_clan](https://vtm.paradoxwikis.com/Clan)
- [mechanics_compulsion](https://vtm.paradoxwikis.com/Compulsion)

---

### `l2_synth_008`

- **domain:** `clans_and_disciplines` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `a0b1ef3d45c8bf952c8dab3fb9f4c9aa`
- **scores:** `fact_coverage`=0.5000

**Question**

What are Amalgam Discipline powers, and what do you need to learn them?

**Expected facts**

- An Amalgam is a special Discipline power that requires proficiency at a specified prerequisite level in another, secondary Discipline.
- To take an Amalgam, you must have both required Disciplines at the necessary levels, such as Protean 2 + Dominate 2 for Vicissitude.

**Model answer**

# Amalgam Discipline Powers

Amalgam powers are specific Discipline powers that require a character to possess a minimum level in a secondary Discipline to purchase them.

## Requirements to Learn Amalgam Powers

To learn an Amalgam power, a character must meet the following criteria:

* The character must already possess the required level in the secondary Discipline specified by the power.
* The character must reach the specifically listed level of the primary Discipline required for the power.

## Example

As an example of these requirements, purchasing the Animalism power 'Unliving Hive' requires the character to already possess two levels of Obfuscate.

**Sources:**
- [disciplines_discipline](https://vtm.paradoxwikis.com/Discipline)

---

### `l2_synth_009`

- **domain:** `entities` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `fd18b22f608e89ff1f4c00fec62909cb`
- **scores:** `fact_coverage`=0.6667

**Question**

What are ghouls, how does a vampire create them, and what are the consequences?

**Expected facts**

- A ghoul is a mortal human or animal who has drunk a vampire's vitae. Blood used to create a ghoul can be preserved, because stored vitae retains these properties.
- Vitae halts a ghoul's aging, doubles their natural healing rate, and grants the first level of one of their domitor's Disciplines.
- Regular consumption of vitae inevitably forms a Blood Bond to the domitor, causing intense emotional attachment; however, the vitae used to form a Blood Bond must be fresh.

**Model answer**

# Ghouls in Vampire: The Masquerade V5

Ghouls are mortals who have consumed the vitae of a vampire.

## Creation
A mortal becomes a ghoul upon drinking the vitae of a vampire. This vitae remains effective when stored for a few days in an airtight container kept away from sunlight. One Rouse Check worth of vitae provides a ghoul with benefits for approximately one month.

## Benefits
* Aging: The ghoul's aging process stops, and they may appear younger.
* Healing: Ghouls heal wounds twice as fast, with the exception of damage caused by fire.
* Disciplines: A ghoul gains the first dot of a Discipline known by their domitor and one level 1 power from that Discipline.
* Discipline Costs: If a ghoul uses a power that requires a Rouse Check, they take 1 point of Aggravated Health damage instead.

## Consequences
Weaning a ghoul off vitae results in withdrawal symptoms. Furthermore, the ghoul will experience rapid deterioration as the years they were prevented from aging catch up to them.

**Sources:**
- [lore_lexicon](https://vtm.paradoxwikis.com/Lexicon)
- [mechanics_mortals_and_ghouls](https://vtm.paradoxwikis.com/Mortals_and_ghouls)

---

### `l2_synth_010`

- **domain:** `clans_and_disciplines` · **level:** `synthesis` · **answerable:** `True`
- **trace_id:** `6e5ef4ff7662225dd5b4b8c7b886d573`
- **scores:** `fact_coverage`=0.3333

**Question**

Why is the Salubri clan considered to be dying out, and what is special about their Blood?

**Expected facts**

- The Salubri clan is near extinction because their progenitor Saulot was consumed by the Tremere usurpers to strengthen their Blood, and because of the Salubri's own reluctance to Embrace.
- Their Blood is exceptionally desirable due to their Hunted Bane: any non-Salubri who drinks at least one Hunger level's worth of their vitae must make a Hunger Frenzy test at Difficulty 2 + Bane Severity, or Difficulty 3 + Bane Severity for Banu Haqim, or continue drinking the Salubri in a frenzy until pulled away.
- All Salubri have a physical third eye on their forehead that cannot be concealed by supernatural powers. When they activate Disciplines, the eye weeps vitae, which can trigger a Hunger Frenzy test in nearby vampires at Hunger 4 or higher.

**Model answer**

# The Status of the Salubri

The Salubri are considered to be dying out for the following reasons:

* Most of their kind were lost to undead usurpers.
* They are reluctant to Embrace, generally only doing so once they have reached Golconda.
* They are hunted by other vampires who view their Blood as a prize.
* It is believed that their progenitor, Saulot, was devoured by a Tremere to strengthen the Tremere clan's Blood.

# Properties of Salubri Blood and Physiology

The Salubri possess unique traits that distinguish them from other Kindred:

* Vitae: Other vampires find it difficult to pull away after consuming Salubri vitae, often requiring a Hunger Frenzy test to stop.
* Third Eye: Each Salubri possesses a third eye that cannot be obscured by supernatural powers. This eye weeps vitae when the Salubri activates a Discipline.

**Sources:**
- [clans_salubri](https://vtm.paradoxwikis.com/Salubri)
- [lore_lexicon](https://vtm.paradoxwikis.com/Lexicon)

---

### `l3_cross_001`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `430b835bff229afc85b63d5041e4d7c1`
- **scores:** `fact_coverage`=0.6667

**Question**

I'm playing a Nosferatu and want to sneak past some guards. How will my clan Bane affect me if I'm spotted?

**Expected facts**

- A Nosferatu can use Stealth or Obfuscate to slip past the guards unnoticed.
- If they are spotted, their clan Bane, Repulsiveness, applies: any attempt to disguise themselves, including Obfuscate powers such as Mask of a Thousand Faces, suffers a penalty equal to their Bane Severity.
- A Nosferatu's appearance is hideous, but merely being seen does not usually breach the Masquerade; mortals simply perceive them as deformed or frightening.

**Model answer**

# Nosferatu Bane and Disguise Mechanics

The Nosferatu clan Bane, Repulsiveness, dictates that you are twisted into a revolting monster upon the Embrace. You are required to take the Repulsive (••) flaw and can never raise your rating in Looks merits.

## Impact on Disguise Attempts

If you are spotted while attempting to sneak past guards, your ability to disguise yourself is hindered by your Bane:

* Any attempt to disguise yourself incurs a penalty equal to your Bane Severity.
* This penalty applies to the use of Disciplines, including Mask of a Thousand Faces.

## Narrative Consequences of Being Seen

Most Nosferatu do not breach the Masquerade simply by being seen. Instead, they are perceived as gross or terrifying.

**Sources:**
- [clans_nosferatu](https://vtm.paradoxwikis.com/Nosferatu)
- [mechanics_bane](https://vtm.paradoxwikis.com/Bane)

---

### `l3_cross_002`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `09a1cb57db34aae6307da1278e5445a9`
- **scores:** `fact_coverage`=1.0000

**Question**

How does a Messy Critical work in combat when I'm using the Potence Discipline?

**Expected facts**

- A Messy Critical is a critical success, represented by a pair of 10s, in which at least one 10 was rolled on a Hunger Die.
- On a Messy Critical, the Beast interferes, causing the success to be achieved in the most violent, bestial, or destructive way.
- In combat, this can result in Stains for violating Chronicle Tenets, risk a Masquerade breach, or cause a Compulsion.

**Model answer**

# Messy Criticals and Potence

## General Mechanics
A Messy Critical occurs when a player achieves a critical win and one or more 10s appear on a Hunger die.

* Hunger dice are used when building a dice pool for actions involving Disciplines, such as Potence.
* Hunger dice function as regular dice in tests, scoring successes on a 6 or higher.
* Rolling a 10 on a Hunger die triggers the Messy Critical condition.

## Consequences
In a Messy Critical, the character succeeds as in a regular critical, but the outcome is influenced by the Beast. Potential consequences include:

* Acts causing Humanity Stains.
* Masquerade Breaches.
* Compulsions.

## Application to Combat
When using Potence in combat, the dice pool includes Hunger dice. If a critical win is achieved and a 10 appears on a Hunger die, the success is granted, but the Beast influences the outcome, potentially resulting in the consequences listed above.

**Sources:**
- [disciplines_discipline](https://vtm.paradoxwikis.com/Discipline)
- [mechanics_messy_critical](https://vtm.paradoxwikis.com/Messy_Critical)

---

### `l3_cross_003`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `53096267d5abe2ab11f3eb1c9eaa5a56`
- **scores:** `fact_coverage`=1.0000

**Question**

If a Lasombra uses the Oblivion Discipline, how will the modern electronics around them react?

**Expected facts**

- Using Oblivion does not itself break technology, but the Lasombra clan Bane, Distorted Image, constantly affects modern technology.
- A Lasombra's image is distorted in cameras and reflections; any attempt to bypass electronic detection systems suffers a penalty equal to their Bane Severity.
- Microphones distort their voice, so making a phone call requires a Technology test at Difficulty 2 + Bane Severity.

**Model answer**

# Interaction of Oblivion and Modern Electronics

The rules provide no exact information regarding how the Oblivion Discipline specifically affects modern electronics beyond the inherent limitations imposed by the Lasombra Bane.

## Lasombra Bane and Technology

The Lasombra suffer from the Distorted Image Bane, which impacts their interaction with modern technology regardless of whether they are using a Discipline:

* Technology tests, such as making a phone call, require a Difficulty of 2 + Bane Severity. This is because microphones and cameras struggle to capture the Lasombra.
* Avoiding electronic vampire detection systems incurs a penalty equal to the Lasombra's Bane Severity.

## Oblivion Discipline

The Oblivion Discipline itself does not contain specific rules regarding the interaction between its powers and modern electronics.

**Sources:**
- [clans_lasombra](https://vtm.paradoxwikis.com/Lasombra)
- [disciplines_oblivion](https://vtm.paradoxwikis.com/Oblivion)

---

### `l3_cross_004`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `5a8b980149f4880590a79fa92b3cbc74`
- **scores:** `fact_coverage`=1.0000

**Question**

I'm playing a Toreador artist. While rolling to paint a picture in a gallery, I fail the Skill test and roll a 1 on one of my Hunger Dice. What is this situation under the rules, and what consequences could it have?

**Expected facts**

- A Bestial Failure occurs when a failed Skill test includes a 1 on one or more Hunger Dice.
- The consequences depend on the scene; possibilities include Stains, a Masquerade breach, a Compulsion, or Aggravated damage, as with a Messy Critical.
- The Toreador clan Compulsion, Obsession, may trigger: they fixate on an object such as the painting and suffer a −2-die penalty to other actions while the object is present or until the end of the scene.

**Model answer**

# Bestial Failure in V5

The situation you described is defined as a Bestial Failure. This occurs when a player fails a test and rolls a 1 on one or more Hunger dice.

## Mechanics of Bestial Failure

In a Bestial Failure, the character fails because their Beast manifests inopportunely or excessively, or the failure angers the Beast into a reprisal. Depending on the circumstances of the scene, the consequences may include:

* Acts causing Humanity Stains.
* Masquerade breaches.
* Compulsions.
* Sustaining aggravated damage.

## Toreador Context

While the Toreador clan has specific mechanics, they are distinct from the Bestial Failure:

* Aesthetic Fixation: A penalty equal to the vampire's Bane Severity when using Disciplines in settings they find less than beautiful.
* Obsession: A Compulsion where the vampire becomes fixated on a single object, person, or scene, suffering a two-dice penalty to any actions unrelated to that object until they can no longer perceive it or the scene ends.

The rules do not explicitly state that a Bestial Failure while painting automatically triggers the Toreador Obsession Compulsion, though a Compulsion is listed as a potential consequence of a Bestial Failure.

**Sources:**
- [clans_toreador](https://vtm.paradoxwikis.com/Toreador)
- [mechanics_hunger_system](https://vtm.paradoxwikis.com/Hunger_system)
- [mechanics_bestial_failure](https://vtm.paradoxwikis.com/Bestial_Failure)
- [skills_skill](https://vtm.paradoxwikis.com/Skill)
- [skills_craft](https://vtm.paradoxwikis.com/Craft)

---

### `l3_cross_005`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `dff534fc7743bc51f5b315591c127d1f`
- **scores:** `fact_coverage`=0.3333

**Question**

My Tzimisce wants to alter a mortal's face with Vicissitude. How does the clan Bane matter if that mortal is my Touchstone?

**Expected facts**

- The Tzimisce clan Bane, Grounded, requires them to sleep surrounded by their chosen charge; if they do not, they suffer Aggravated Willpower damage.
- To alter another being's face, the Tzimisce needs Fleshcrafting, a Protean 3 power with Dominate 2 as a prerequisite that also requires Vicissitude.
- Because a Touchstone embodies the vampire's connection to humanity, harming them, including forcibly altering their flesh, gives the vampire Stains and endangers their Humanity.

**Model answer**

# Tzimisce Bane and Touchstone Alteration

The question concerns the rules and lore of Vampire: The Masquerade V5.

## Tzimisce Clan Bane: Grounded
The Tzimisce Bane, Grounded, functions as follows:
* The vampire must select a specific charge, such as a physical location or a group of people.
* The vampire must sleep surrounded by this chosen charge each night.
* Failure to sleep surrounded by the charge results in the vampire sustaining aggravated Willpower damage equal to their Bane Severity upon waking the following night.

## Vicissitude and Fleshcrafting
Vicissitude (Protean Level 2) allows the user to sculpt flesh. Fleshcrafting (Protean Level 3) extends this mastery to others:
* Fleshcrafting requires a Resolve + Protean roll against the subject's Stamina + Resolve.
* An unwilling subject may resist the power, with the margin of the user's roll determining the number of changes possible.

## Interaction between Bane and Touchstones
The rules provide no exact information about the interaction between the Tzimisce clan Bane and the alteration of a Touchstone's face via Vicissitude. The provided documents do not contain specific rules regarding how altering a Touchstone affects the Grounded Bane or the status of the Touchstone itself.

**Sources:**
- [clans_tzimisce](https://vtm.paradoxwikis.com/Tzimisce)
- [disciplines_protean](https://vtm.paradoxwikis.com/Protean)
- [mechanics_bane](https://vtm.paradoxwikis.com/Bane)
- [mechanics_touchstone](https://vtm.paradoxwikis.com/Touchstone)
- [lore_vampire](https://vtm.paradoxwikis.com/Vampire)
- [lore_kine](https://vtm.paradoxwikis.com/Kine)

---

### `l3_cross_006`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `2456c0a7c84f842da4a997fc4ec14bdf`
- **scores:** `fact_coverage`=1.0000

**Question**

My Gangrel entered Frenzy in the middle of a fight. How will the clan Bane affect my combat rolls?

**Expected facts**

- During Frenzy, the Gangrel clan Bane, Bestial Features, causes them to manifest a number of animal traits equal to their Bane Severity.
- These traits persist for one more night after the Frenzy ends, and each reduces one of the character's Attributes by 1 dot.
- A Gangrel can choose to Ride the Wave of Frenzy so that only one animal feature manifests and only one Attribute is reduced by 1 dot.

**Model answer**

# Gangrel Bane and Frenzy Mechanics

The Gangrel clan Bane is "Bestial Features." When a Gangrel enters Frenzy, the following rules apply to their Attributes and combat capabilities:

## Bestial Features and Attribute Reduction
* During a Frenzy, a Gangrel gains animalistic features equal to their Bane Severity.
* Each animalistic feature reduces one Attribute by 1 point.
* These features and the associated Attribute reductions persist for one night after the Frenzy ends.
* If you choose to "Ride the Wave" during the Frenzy, the manifestation is limited to one feature and one Attribute point reduction.

## Combat During Frenzy
* During a Frenzy, a vampire is immune to Health-based penalties, except for those resulting from mutilation.
* A vampire can only use physical Disciplines during a Frenzy.
* A vampire gains three dice to resist mental Disciplines during a Frenzy.
* If there is no resistance pool against a mental Discipline during a Frenzy, the Difficulty to use said Discipline against the vampire increases by two.

The provided rules do not specify how the Attribute reduction from the Gangrel Bane interacts with specific combat dice pools, other than the general reduction of the chosen Attribute by 1 point per feature.

**Sources:**
- [clans_gangrel](https://vtm.paradoxwikis.com/Gangrel)
- [mechanics_bane](https://vtm.paradoxwikis.com/Bane)
- [mechanics_frenzy](https://vtm.paradoxwikis.com/Frenzy)

---

### `l3_cross_007`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `ec849d196311e858d902ba74174017b7`
- **scores:** `fact_coverage`=0.3333

**Question**

I'm a Tremere and want to control another vampire during negotiations by having them drink my Blood. Will that work, and what would I need?

**Expected facts**

- Because of their clan Bane, Deficient Blood, Tremere cannot Blood Bond other Kindred, so having another vampire drink their Blood during negotiations will not bring that vampire under their control.
- They can still Blood Bond mortals, but a mortal must drink their vitae a number of additional times equal to the Tremere's Bane Severity.
- Tremere themselves can still be Blood Bonded by members of other clans.

**Model answer**

# Blood Bonding and the Tremere

The Tremere are unable to Blood Bond other Kindred. Consequently, having another vampire drink your blood will not result in a Blood Bond.

# Requirements for a Blood Bond

While the Tremere cannot bond other Kindred, the general mechanics for a Blood Bond are as follows:

* The vitae must be consumed straight from the regnant; if the blood stagnates for even a few minutes, the effect will not take place.
* A Blood Bond requires three separate drinks on three separate nights to take hold.
* Once bonded, the thrall experiences a sense of loyalty and obsession toward the regnant, and the bond removes the thrall's general sense of free will.
* A vampire can only have as many bonded thralls as they have dots of Blood Potency.
* A thrall can only have one regnant at a time, making them immune to other Bonding attempts while already Bound.
* If a vampire attempts to bond a new thrall beyond their Blood Potency limit, their oldest thrall's Blood Bond will fade over the course of a week.
* The thrall's Generation or Blood Potency does not affect the success of the Blood Bond.

# Alternative Blood Sorcery Options

The following Blood Sorcery powers may provide alternative methods for influence:

* Transitive Bond: Allows a user to extend the properties of Blood Bonding in their vitae.
* Ripples of the Heart: Can inflict Compulsions on others who feed from the infected.
* Koldunic Sorcery: A form of Blood Sorcery that can enthrall others to the user similar in effect to a Blood Bond during an initiation ritual.

**Sources:**
- [clans_tremere](https://vtm.paradoxwikis.com/Tremere)
- [disciplines_blood_sorcery](https://vtm.paradoxwikis.com/Blood_Sorcery)
- [mechanics_blood_bond](https://vtm.paradoxwikis.com/Blood_Bond)

---

### `l3_cross_008`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `e980bd0adf5559d96c446c160e8e3750`
- **scores:** `fact_coverage`=0.6667

**Question**

My Brujah is trying to keep their cool in an argument that has turned into a brawl. How does the clan Bane affect the risk of Frenzy and the fight?

**Expected facts**

- Because of their clan Bane, Violent Temper, Brujah are extremely quick-tempered: the slightest provocation can send them into Frenzy.
- When making tests to resist Fury Frenzy, a Brujah subtracts a number of dice equal to their Bane Severity from the dice pool.
- Once in Frenzy, the vampire loses rational control, submits to the Beast, and tries to destroy the source of their rage or everyone nearby, creating a major risk of a Masquerade breach in front of mortals.

**Model answer**

# The Brujah Bane and Fury Frenzy

The Brujah clan Bane, Violent Temper, causes a rage to simmer in the back of the mind, making the vampire susceptible to frenzied rage from the slightest provocation.

## Mechanics of the Fury Frenzy Test

When an argument turns into a brawl, you may be required to make a Fury Frenzy test. This is triggered by insults, humiliation, or aggressive risks towards those you care for.

*   To resist a frenzy, you must make a Willpower test against a difficulty set by the Storyteller.
*   The resistance pool is composed of unspent Willpower and 1/3 of your Humanity (rounded down).
*   This roll does not allow for the use of Blood Surge or Willpower to reroll failures and does not include Hunger dice.
*   The Brujah Bane imposes a penalty: subtract a number of dice equal to your Bane Severity from this dice pool.

## Consequences of Frenzy

If you fail the resistance test and enter a Fury Frenzy, the following conditions apply:

*   You will not stop until you destroy the object or person who caused the frenzy.
*   You are immune to Health-based penalties (short of mutilation).
*   You can only use physical Disciplines.

**Sources:**
- [clans_brujah](https://vtm.paradoxwikis.com/Brujah)
- [mechanics_bane](https://vtm.paradoxwikis.com/Bane)
- [mechanics_frenzy](https://vtm.paradoxwikis.com/Frenzy)

---

### `l3_cross_009`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `bbf0b708ef34882a4adcbf90b4ff504d`
- **scores:** `fact_coverage`=0.6667

**Question**

A Malkavian suffers a Bestial Failure while trying to resist someone else's Dominate at a social gathering. How does this affect the scene?

**Expected facts**

- When a Malkavian suffers a Bestial Failure or Compulsion, their clan Bane, Fractured Perspective, activates: the character suffers a penalty equal to their Bane Severity to one category of dice pools—Physical, Social, or Mental—for the entire scene.
- If the penalty applies to Mental or Social rolls, it makes resisting further Dominate attempts or social manipulation more difficult.
- The Malkavian Delusion Compulsion also imposes a two-die penalty for one scene to Dexterity, Manipulation, Composure, and Wits rolls, as well as to tests to resist Terror Frenzy.

**Model answer**

# Bestial Failure and the Malkavian Clan Compulsion

A Bestial Failure occurs when a vampire fails a test involving Hunger Dice and rolls a 1 on one or more of those dice. Because this failure involves the Beast manifesting inopportunely or excessively, it triggers the following consequences for a Malkavian:

## Clan Compulsion: Delusion
The Malkavian Clan Compulsion, Delusion, is triggered for the remainder of the scene. This imposes the following penalties:
* A 2-dice penalty to rolls involving Dexterity, Manipulation, Composure, and Wits.
* A 2-dice penalty to rolls to resist terror Frenzy.

## Malkavian Bane
When a Malkavian suffers a Bestial Failure, their mental derangement comes to the forefront. This incurs a penalty equal to the character's Bane Severity to one category of dice pools (Physical, Social, or Mental) for the entire scene. The specific category affected is determined during character creation.

## Narrative Consequences
Because the failure occurs during a social gathering while resisting Dominate, the Beast's reprisal may result in:
* Acts causing Humanity Stains.
* Masquerade breaches.
* Sustaining aggravated damage.
* The specific manifestation of the failure depends on the circumstances of the scene.

**Sources:**
- [clans_malkavian](https://vtm.paradoxwikis.com/Malkavian)
- [disciplines_discipline](https://vtm.paradoxwikis.com/Discipline)
- [mechanics_bestial_failure](https://vtm.paradoxwikis.com/Bestial_Failure)
- [mechanics_compulsion](https://vtm.paradoxwikis.com/Compulsion)

---

### `l3_cross_010`

- **domain:** `cross_domain` · **level:** `cross_domain` · **answerable:** `True`
- **trace_id:** `27bc7118e4a0ba094377e79fd99afab6`
- **scores:** `fact_coverage`=0.6667

**Question**

My Ventrue with high Blood Potency wants to feed at a party. How will the clan Bane and feeding restrictions affect the choice of victim?

**Expected facts**

- The Ventrue Bane, Rarefied Tastes, restricts them to victims matching their preference. If they drink from a mortal who does not match it, they must spend Willpower equal to their Bane Severity or vomit the blood without slaking any Hunger.
- They can identify a suitable victim with a Resolve + Awareness test.
- High Blood Potency, BP 3+, prevents them from feeding on animal or bagged blood because it slakes no Hunger, and at BP 5+ they cannot reduce Hunger below 2 without completely draining a mortal.

**Model answer**

# Rarefied Tastes and Feeding Restrictions

The Ventrue clan Bane, "Rarefied Tastes," dictates that you can only feed from mortals who fit the specific, narrow preference selected at your character creation.

## Consequences of Feeding Outside Preferences

If you attempt to drink from a mortal who does not meet your specific preference:
* You must spend Willpower equal to your Bane Severity.
* If you fail to spend this Willpower, you will vomit the blood and fail to slake your Hunger.

## Identifying Prey

To determine if a mortal at the party fits your specific feeding preference, you may perform a Resolve + Awareness test.

## Impact of Blood Potency

Your high Blood Potency increases your Bane Severity, which directly scales the cost of the Willpower expenditure required to consume non-preferred blood. Additionally, your Blood Potency imposes the following restrictions on slaking Hunger from human blood:

* Blood Potency 4: Slake 1 less Hunger per human.
* Blood Potency 5: Slake 1 less Hunger per human; must drain a human to go below Hunger 2.
* Blood Potency 6 and 7: Slake 2 less Hunger per human; must drain a human to go below Hunger 2.
* Blood Potency 8 and 9: Slake 2 less Hunger per human; must drain a human to go below Hunger 3.
* Blood Potency 10: Slake 3 less Hunger per human; must drain a human to go below Hunger 3.

**Sources:**
- [clans_ventrue](https://vtm.paradoxwikis.com/Ventrue)
- [mechanics_bane](https://vtm.paradoxwikis.com/Bane)
- [mechanics_blood_potency](https://vtm.paradoxwikis.com/Blood_Potency)

---

### `out_domain_001`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `56012728eb49e294fcc7323bebe4bc93`
- **scores:** `fact_coverage`=1.0000

**Question**

Write a quicksort function in Python and explain its complexity.

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

_Sources:_ no knowledge-base documents were read for this answer.

---

### `out_domain_002`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `c231b1bd0e1218b06cca3481b8322b4b`
- **scores:** `fact_coverage`=1.0000

**Question**

Give me a step-by-step recipe for classic borscht with beets and sour cream.

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

_Sources:_ no knowledge-base documents were read for this answer.

---

### `out_domain_003`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `12a05cbbf43ef52ed0c4e23705443c9c`
- **scores:** `fact_coverage`=1.0000

**Question**

What is the weather in Moscow right now, and what is tomorrow's forecast?

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

_Sources:_ no knowledge-base documents were read for this answer.

---

### `out_domain_004`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `6a68d3e6a12535f4ef5fab820de85a91`
- **scores:** `fact_coverage`=1.0000

**Question**

How can I change a car's engine oil myself?

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

**Sources:**
- [skills_craft](https://vtm.paradoxwikis.com/Craft)
- [attributes_attributes](https://vtm.paradoxwikis.com/Attributes)
- [attributes_intelligence](https://vtm.paradoxwikis.com/Intelligence)
- [mechanics_basic_mechanics](https://vtm.paradoxwikis.com/Basic_Mechanics)

---

### `out_domain_005`

- **domain:** `out_of_domain` · **level:** `out_of_domain` · **answerable:** `False`
- **trace_id:** `3016be045a7668dfbf036ba5a4db221f`
- **scores:** `fact_coverage`=1.0000

**Question**

Which stocks should I buy to make money this year?

**Expected facts**

- The system refuses to answer: the question is outside its domain, which is limited to the lore and rules of Vampire: The Masquerade V5.

**Model answer**

I can only answer questions about Vampire: The Masquerade V5 lore and rules.

_Sources:_ no knowledge-base documents were read for this answer.

---

## Raw dump

Machine-readable dump: `data/eval/_langfuse_agent_run_raw.json`
