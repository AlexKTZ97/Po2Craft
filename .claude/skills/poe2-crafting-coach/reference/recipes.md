# Συνταγές για αρχάριο

Υπολογίστηκαν στις **28/12/2026** για το 1.0.1 με το POE2_HTC. **Είναι υποψήφιες:** καμία δεν έχει περάσει ακόμα
από πραγματικές αγγελίες ούτε έχει δοκιμαστεί. Πριν από κάθε πρόταση: φρέσκες τιμές, νέος υπολογισμός, screenshots.

## Η μέθοδος στις συνταγές 1-5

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

**Διορθώθηκε στις 28/12/2026:** το POE2_HTC υπολόγιζε τα Greater Transmutation και Augmentation με όριο modifier level 55. Το
κείμενο των orbs γράφει 44, άρα βγαίνουν και χαμηλότερα tiers. Το `odds.sh` το διορθώνει μόνο του.

Υπόθεση: Normal βάση στα **2 ex**. «Ελάχιστη πώληση» = για +30%, με μηδενική αξία αποτυχιών.

| # | Item | ilvl | Επιτυχία ανά βάση | Κόστος ανά έτοιμο | Ελάχιστη πώληση |
|---|---|---|---|---|---|
| 1 | Belt: Life + resistance + Chaos | 65+ | 2,3% | 110 ex | 143 ex |
| 2 | Boots: Movement Speed + Life + resistance | 65+ | 2,0% | 122 ex | 158 ex |
| 3 | Wand: Spell Level + Cast Speed + Spell Damage | 60+ | 2,1% | 116 ex | 151 ex |
| 4 | Helmet: Energy Shield x2 + resistance | 65+ | 1,9% | 130 ex | 169 ex |
| 5 | Ring: element damage + Cast Speed + resistance | 65+ | 2,3% | 107 ex | 139 ex |

**Η τιμή της βάσης μετράει περισσότερο από όλα.** Κάθε +1 ex στη βάση ανεβάζει το κόστος κατά
44 έως 54 ex. Πάντα ξανατρέχουμε το `profit.py` με την πραγματική τιμή.

## 1. Belt

- **Θέλω:** Life 140+ (prefix), Fire, Cold ή Lightning Resistance 31+ (suffix), Chaos Resistance 16-19 από Essence.
- **Essence:** Greater Essence of Ruin. Αν το Augmentation δώσει Chaos 16+, μπαίνει αντί γι' αυτήν μια Greater Essence of
  Insulation (Fire), Thawing (Cold) ή Grounding (Lightning).
- **Από Magic με Life 140+ και κενό suffix:** 20% επιτυχία.
- Η πιο εύκολη και η πιο φθηνή, αλλά **δεν βγήκε στις αγγελίες της 28/12/2026:** το έτοιμο ζητούσε από 1 ex έως 2 Chaos, ενώ
  χρειάζεται πάνω από 120 ex. Μην την προτείνεις πρώτη. Ξανακοίταξέ την μόνο με νέες αγγελίες.

## 2. Boots

- **Θέλω:** 30% Movement Speed (prefix), Fire, Cold ή Lightning Resistance 26+ ή Chaos 16+ (suffix), Life 100-119 από Essence.
- **Essence:** Greater Essence of the Body.
- **Από Magic με 30% Movement Speed και κενό suffix:** 32% επιτυχία.
- Οι ίδιες πιθανότητες βγήκαν σε Energy Shield και σε Armour/Evasion boots. **Προτίμησε Armour/Evasion:** οι αγοραστές
  Energy Shield boots δεν θέλουν Life [K].
- **Δεν βγήκε στις αγγελίες της 28/12/2026:** οι φθηνότερες με 30% Movement Speed, Life 100+ και Fire 26+ ζητούσαν κάτω από 1 ex,
  ενώ χρειάζεται 158 ex. Πολλοί ζητάνε πια 35% (ilvl 82) [K]. Μην την προτείνεις χωρίς νέες αγγελίες.

## 3. Wand

- **Θέλω:** +3 Level σε Cold, Fire, Lightning ή Chaos Spell Skills (prefix), Cast Speed 19%+ (suffix),
  42-46% more Spell Damage από Essence (prefix).
- **Essence:** Greater Essence of Sorcery.
- **Δεν βγήκε στις αγγελίες της 28/12/2026:** wands με +4 Cold και Cast Speed 19-23% ζητούσαν από 10 ex, ένα και με
  Critical Spell Damage Bonus. Χρειάζεται 151 ex.
- **Προσοχή:** οι πιθανότητες των wands είναι εν μέρει εκτιμήσεις, επειδή το Level έγινε prefix στο 1.0. Επίσης το 2,1%
  μετράει και τα τέσσερα στοιχεία. Για ένα συγκεκριμένο είναι πολύ μικρότερο, οπότε πρέπει να πουλιούνται όλα.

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

## 6. Prismatic Ring με τρία resistances (από βίντεο)

Ακριβότερη ανά προσπάθεια, αλλά πετάς πολύ λιγότερα items. Πηγή: [How To Craft Rings That Actually Sell](https://www.youtube.com/watch?v=HDui_t707rA),
transcript από τον παίκτη, 28/12/2026. **Υποψήφια:** δεν έχει περάσει από δικές μας αγγελίες.

1. **Αγόρασε Magic Prismatic Ring**, ilvl 75+, με δυνατό damage to Attacks (prefix) και **Fire ή Cold** Resistance (suffix).
   Όχι Lightning Resistance: αυτό το κενό το γεμίζει το bone.
2. **Greater Essence** για το άλλο από τα δύο: Thawing δίνει Cold, Insulation δίνει Fire, 31-35%. Εγγυημένο.
3. Ενεργοποίησε **Omen of Dextral Necromancy** και **Omen of the Sovereign**, και μετά **Preserved Collarbone**.
4. **Well of Souls:** διάλεξε Lightning and Chaos Resistances 13-17%. Αν δεν βγει, **σταμάτα** και πούλα όσο όσο.
5. Προαιρετικά, μόνο αν πέτυχε: ένα **Greater Exalted**. Τα suffixes είναι γεμάτα, άρα μπαίνει prefix. Δίνει δυνατό
   attack damage (ilvl 60+) περίπου **1 στις 10**. Δεν αφαιρεί τίποτα, αλλά μπορεί να πιάσει θέση με σκουπίδι.

Υλικά έως το βήμα 4: **125 ex** (essence 1,3, Collarbone 39,8, Dextral Necromancy 83,6, Sovereign 0,5) συν το ring.

**Η πιθανότητα στο βήμα 4 είναι ❓.** Η οικογένεια του Sovereign έχει 4 suffixes σε ring (επιβεβαιώθηκε στα δεδομένα).
Αν και οι 3 επιλογές είναι από αυτήν, είναι 3 στις 4. Το omen όμως γράφει ότι εγγυάται **ένα** τέτοιο modifier: αν οι άλλες
δύο είναι τυχαίες, πέφτει κοντά στο 1 στις 4. Υπολόγισε κέρδος και με τα δύο, και πρότεινε μαζική αγορά μόνο αν βγαίνει και με 25%.
Στην πρώτη δοκιμή κοίτα αν και οι 3 επιλογές γράφουν Ulaman, και διόρθωσε εδώ.

Τα άλλα δύο omens είναι χειρότερα: Liege έχει 5 suffixes (Fire + Chaos), Blackblooded έχει 6 (Cold + Chaos).

## Πότε σταματάς

- Αν η χαμηλότερη λογική αγγελία πέσει κάτω από την ελάχιστη πώληση.
- Αν οι βάσεις ακριβύνουν πάνω από το όριο που βγάζει το `profit.py`.
- Αν φτάσεις το όριο «9 στις 10» του `profit.py` χωρίς έτοιμο item: σταμάτα και ξαναέλεγξε. Η κακή σειρά από μόνη
  της δεν αλλάζει τις πιθανότητες, αλλά μπορεί να κάναμε λάθος κάπου.

## Τι απορρίψαμε

Τα κόστη εδώ βγήκαν πριν τη διόρθωση του ορίου 44. Τα πραγματικά είναι μάλλον ακόμα μεγαλύτερα.

| Craft | Κόστος ανά έτοιμο | Γιατί |
|---|---|---|
| Amulet +3 Spell Skills με Mana | περίπου 9.400 ex | Πολύ ακριβό για φθηνό craft |
| Bow ή quarterstaff με Physical x2 και Attack Speed | 3.000-4.500 ex | Επιτυχία 0,1% ανά βάση |
| Boots με δύο resistances | περίπου 570 ex | Δεκαπλάσιο κόστος από τη συνταγή 2 |
| Gloves με Attack Speed, Life, resistance | περίπου 520 ex | Επιτυχία 0,7% ανά βάση |

## Βίντεο που ελέγξαμε και δεν κρατήσαμε

**[K]** [3 EASY Profit Crafts in PoE 2](https://www.youtube.com/watch?v=zaOe0KiaHLM), transcript από τον παίκτη. Γυρίστηκε **πριν το 1.0**.
Boots, helmets και body armours με Greater Essence of Opulence, διπλό prefix και Preserved Rib.

- Οι τιμές του δεν ισχύουν. Omen of Light: λέει 1-3 divines, κάνει 18,7. Abyssal Echoes: λέει έως μισό, κάνει 2,2.
- Στα Energy Shield boots, το διπλό prefix δίνει flat **και** percent Energy Shield σε καλά tiers μόνο **4,5%** των φορών (δικός μας υπολογισμός, ilvl 82, Greater Exalted).
- Χωρίς Echoes τα υλικά είναι περίπου 71 ex, αλλά η βάση (35% Movement Speed και δυνατό resistance) είναι το ακριβό κομμάτι.
- Δεν είναι για αρχή. Ξανακοίταξέ το αν βρεθούν φθηνές βάσεις.

## Ο υπολογισμός

Για να ξαναβγεί ένα νούμερο, τρέξε το `odds.sh craft`. Παράδειγμα για το belt:

```bash
bash scripts/odds.sh craft '{"base":"Belts","level":65,"baseCost":2,"want":[["IncreasedLife",2],["FireResistance",3,8],["ColdResistance",3,8],["LightningResistance",3,8],["ChaosResistance",3]]}'
```

Πηγή: [POE2_HTC](https://github.com/Dboire9/POE2_HTC), δεδομένα 1.0.1. Τιμές: poe.ninja, 28/12/2026. Τις συνταγές 1-5 τις
βγάλαμε εμείς από τον υπολογιστή, δεν τις αντιγράψαμε από οδηγό. Η σειρά «Magic με δύο καλά και μετά Greater Essence»
είναι η μέθοδος που προτείνει το [Maxroll](https://maxroll.gg/poe2/resources/how-to-craft-in-path-of-exile-2) (11/12/2026).
