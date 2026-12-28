# Συνταγές για αρχάριο

Υπολογίστηκαν στις **28/12/2026** για το 1.0.1 με το POE2_HTC. **Είναι υποψήφιες:** καμία δεν έχει περάσει ακόμα
από πραγματικές αγγελίες ούτε έχει δοκιμαστεί. Πριν από κάθε πρόταση: φρέσκες τιμές, νέος υπολογισμός, screenshots.

## Η μέθοδος είναι ίδια σε όλες

1. **Greater Orb of Transmutation** σε Normal βάση. Βγαίνει 1 modifier.
   - Είναι ένα από τα δύο που ψάχνουμε; Συνέχισε. Αλλιώς άσε το item και πάρε άλλη βάση.
2. **Greater Orb of Augmentation**. Βγαίνει δεύτερο modifier.
   - Είναι και το άλλο που ψάχνουμε; Συνέχισε. Αλλιώς άσε το item.
3. **Greater Essence**. Το κάνει Rare με το τρίτο modifier **εγγυημένο**.
4. **Σταμάτα και πούλα.** Μην πατάς Exalted «να δούμε τι θα βγει». Τέταρτο modifier μόνο αν το δείξει νέος υπολογισμός.

Τα πιθανά αποτελέσματα σε κάθε βήμα είναι πολλά, και τα περισσότερα items πετιούνται. Αυτό είναι φυσιολογικό.

**Συντόμευση:** αν πουλιέται φθηνά ένα **Magic** item που έχει ήδη τα δύο σωστά modifiers, κάνεις μόνο το βήμα 3 με
100% επιτυχία. Αυτό ψάχνουμε πρώτο. Αν έχει μόνο το ένα και κενή την άλλη πλευρά, ξεκινάς από το βήμα 2.

## Σύνοψη

Υπόθεση: Normal βάση στα **2 ex**. «Ελάχιστη πώληση» = για +30%, με μηδενική αξία αποτυχιών.

| # | Item | ilvl | Επιτυχία ανά βάση | Κόστος ανά έτοιμο | Ελάχιστη πώληση |
|---|---|---|---|---|---|
| 1 | Belt: Life + resistance + Chaos | 65+ | 8,6% | 32 ex | 42 ex |
| 2 | Boots: Movement Speed + Life + resistance | 65+ | 4,5% | 54 ex | 70 ex |
| 3 | Wand: Spell Level + Cast Speed + Spell Damage | 60+ | 3,2% | 77 ex | 100 ex |
| 4 | Helmet: Energy Shield x2 + resistance | 65+ | 3,2% | 77 ex | 100 ex |
| 5 | Ring: element damage + Cast Speed + resistance | 65+ | 1,9% | 129 ex | 168 ex |

**Η τιμή της βάσης μετράει περισσότερο από όλα.** Κάθε +1 ex στη βάση ανεβάζει το κόστος κατά 12 ex στο belt και
κατά 52 ex στο ring. Πάντα ξανατρέχουμε το `profit.py` με την πραγματική τιμή.

## 1. Belt

- **Θέλω:** Life 140+ (prefix), Fire, Cold ή Lightning Resistance 31+ (suffix), Chaos Resistance 16-19 από Essence.
- **Essence:** Greater Essence of Ruin. Αν το Augmentation δώσει Chaos 16+, μπαίνει αντί γι' αυτήν μια Greater Essence of
  Insulation (Fire), Thawing (Cold) ή Grounding (Lightning).
- **Από Magic με Life 140+ και κενό suffix:** 35% επιτυχία.
- **Γιατί αυτή πρώτη:** η πιο εύκολη και η πιο φθηνή.

## 2. Boots

- **Θέλω:** 30% Movement Speed (prefix), Fire, Cold ή Lightning Resistance 26+ ή Chaos 16+ (suffix), Life 100-119 από Essence.
- **Essence:** Greater Essence of the Body.
- **Από Magic με 30% Movement Speed και κενό suffix:** 32% επιτυχία.
- Οι ίδιες πιθανότητες βγήκαν σε Energy Shield και σε Armour/Evasion boots.

## 3. Wand

- **Θέλω:** +3 Level σε Cold, Fire, Lightning ή Chaos Spell Skills (prefix), Cast Speed 19%+ (suffix),
  42-46% more Spell Damage από Essence (prefix).
- **Essence:** Greater Essence of Sorcery.
- **Προσοχή:** οι πιθανότητες των wands είναι εν μέρει εκτιμήσεις, επειδή το Level έγινε prefix στο 1.0. Επίσης το 3,2%
  μετράει και τα τέσσερα στοιχεία. Για ένα συγκεκριμένο είναι 0,8%, οπότε πρέπει να πουλιούνται όλα.

## 4. Helmet

- **Θέλω:** flat Energy Shield 48+ (prefix), Fire, Cold ή Lightning Resistance 31+ ή Chaos 16+ (suffix), 68-79% increased
  Energy Shield από Essence (prefix).
- **Essence:** Greater Essence of Enhancement.
- Πάρε βάση με υψηλό Energy Shield, γιατί το ποσοστό πολλαπλασιάζει τη βάση.

## 5. Ring

- **Θέλω:** Fire, Cold, Lightning ή Chaos Damage 24%+ (prefix), Cast Speed 15%+ (suffix), Fire, Cold ή Lightning
  Resistance 31-35 από Essence.
- **Essence:** Greater Essence of Insulation, Thawing ή Grounding. Διάλεξε όποια πουλάει καλύτερα.
- Η πιο ακριβή και με τη μεγαλύτερη τύχη. Μόνο αν οι αγγελίες δείξουν καθαρή διαφορά.

## Πότε σταματάς

- Αν η χαμηλότερη λογική αγγελία πέσει κάτω από την ελάχιστη πώληση.
- Αν οι βάσεις ακριβύνουν πάνω από το όριο που βγάζει το `profit.py`.
- Αν φτάσεις το όριο «9 στις 10» του `profit.py` χωρίς έτοιμο item: σταμάτα και ξαναέλεγξε. Η κακή σειρά από μόνη
  της δεν αλλάζει τις πιθανότητες, αλλά μπορεί να κάναμε λάθος κάπου.

## Τι απορρίψαμε

| Craft | Κόστος ανά έτοιμο | Γιατί |
|---|---|---|
| Amulet +3 Spell Skills με Mana | περίπου 9.400 ex | Πολύ ακριβό για φθηνό craft |
| Bow ή quarterstaff με Physical x2 και Attack Speed | 3.000-4.500 ex | Επιτυχία 0,1% ανά βάση |
| Boots με δύο resistances | περίπου 570 ex | Δεκαπλάσιο κόστος από τη συνταγή 2 |
| Gloves με Attack Speed, Life, resistance | περίπου 520 ex | Επιτυχία 0,7% ανά βάση |

## Ο υπολογισμός

Για να ξαναβγεί ένα νούμερο, τρέξε το `odds.sh craft`. Παράδειγμα για το belt:

```bash
bash scripts/odds.sh craft '{"base":"Belts","level":65,"baseCost":2,"want":[["IncreasedLife",2],["FireResistance",3,8],["ColdResistance",3,8],["LightningResistance",3,8],["ChaosResistance",3]]}'
```

Πηγή: [POE2_HTC](https://github.com/Dboire9/POE2_HTC), δεδομένα 1.0.1. Τιμές: poe.ninja, 28/12/2026. Τις συνταγές τις
βγάλαμε εμείς από τον υπολογιστή, δεν τις αντιγράψαμε από οδηγό. Η σειρά «Magic με δύο καλά και μετά Greater Essence»
είναι η μέθοδος που προτείνει το [Maxroll](https://maxroll.gg/poe2/resources/how-to-craft-in-path-of-exile-2) (11/12/2026).
