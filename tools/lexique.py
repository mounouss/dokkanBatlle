"""Traductions françaises des catégories, des liens et des formules de compétences.
Ce sont des traductions maison : corrige librement une ligne si tu préfères le terme affiché en jeu,
puis relance  python tools/build_characters.py"""
import re

CATS = dict(l.split(' = ') for l in '''Warriors Raised on Earth = Guerriers élevés sur Terre
Bond of Parent and Child = Lien parent-enfant
Pure Saiyans = Saiyans de sang pur
Goku's Family = Famille de Goku
Bond of Friendship = Lien d'amitié
Accelerated Battle = Combat accéléré
Kamehameha = Kamehameha
Power Beyond Super Saiyan = Puissance au-delà du Super Saiyan
Gifted Warriors = Guerriers de génie
Time Travelers = Voyageurs du temps
Space-Traveling Warriors = Guerriers de l'espace
Hybrid Saiyans = Saiyans métis
Super Saiyans = Super Saiyans
Majin Buu Saga = Saga Majin Boo
Turtle School = École de la Tortue
Bond of Master and Disciple = Lien maître-disciple
Transformation Boost = Renfort par transformation
Joined Forces = Forces réunies
Battle of Fate = Combat du destin
Full Power = Pleine puissance
Terrifying Conquerors = Terribles conquérants
Battle of Wits = Combat de stratégie
Final Trump Card = Dernier atout
Movie Heroes = Héros des films
Siblings' Bond = Lien fraternel
Vegeta's Family = Famille de Vegeta
Resurrected Warriors = Guerriers ressuscités
Realm of Gods = Royaume des dieux
Worthy Rivals = Dignes rivaux
Youth = Jeunesse
Crossover = Crossover
Fused Fighters = Combattants fusionnés
Artificial Life Forms = Formes de vie artificielles
Androids/Cell Saga = Saga Cyborgs/Cell
Entrusted Will = Volonté transmise
Target: Goku = Cible : Goku
Dragon Ball Seekers = Chercheurs de Dragon Balls
Revenge = Vengeance
Super Heroes = Super-héros
Mastered Evolution = Évolution maîtrisée
Universe Survival Saga = Saga Survie de l'Univers
Planetary Destruction = Destruction planétaire
Movie Bosses = Boss des films
Future Saga = Saga du futur
Earthlings = Terriens
Sworn Enemies = Ennemis jurés
Inhuman Deeds = Actes inhumains
Worldwide Chaos = Chaos mondial
Storied Figures = Figures légendaires
Legendary Existence = Existence légendaire
Time Limit = Temps limité
Exploding Rage = Explosion de rage
Defenders of Justice = Défenseurs de la justice
Androids = Cyborgs
Connected Hope = Espoir partagé
Powerful Comeback = Retour en force
Peppy Gals = Femmes de caractère
Rapid Growth = Croissance rapide
Saviors = Sauveurs
Wicked Bloodline = Lignée diabolique
All-Out Struggle = Lutte acharnée
Special Pose = Pose spéciale
Super Saiyan 2 = Super Saiyan 2
GT Heroes = Héros de GT
Miraculous Awakening = Éveil miraculeux
Corroded Body and Mind = Corps et esprit corrompus
Dragon Ball Heroes = Dragon Ball Heroes
Potara = Potara
DB Saga = Saga Dragon Ball
Planet Namek Saga = Saga Namek
Giant Ape Power = Puissance du singe géant
Fusion = Fusion
Power Absorption = Absorption de puissance
Low-Class Warrior = Guerrier de classe inférieure
Saiyan Saga = Saga des Saiyans
World Tournament = Championnat du monde
Representatives of Universe 7 = Représentants de l'Univers 7
Otherworld Warriors = Guerriers de l'au-delà
Heavenly Events = Événements célestes
Super Saiyan 3 = Super Saiyan 3
Giant Form = Forme géante
Shadow Dragon Saga = Saga des dragons maléfiques
Majin Power = Puissance Majin
Universe 6 = Univers 6
Namekians = Nameks
GT Bosses = Boss de GT
Team Bardock = Équipe Bardock
Ginyu Force = Commando Ginyu
Universe 11 = Univers 11'''.split('\n'))

LINKS = dict(l.split(' = ') for l in '''All in the Family = Histoire de famille
Android Assault = Assaut des cyborgs
Attack of the Clones = Attaque des clones
Auto Regeneration = Autorégénération
Battlefield Diva = Diva du champ de bataille
Berserker = Berserker
Big Bad Bosses = Grands méchants
Blazing Battle = Combat enflammé
Bombardment = Bombardement
Brainiacs = Cerveaux
Brutal Beatdown = Correction brutale
Budding Warrior = Guerrier en herbe
Champion's Strength = Force du champion
Cold Judgment = Jugement froid
Connoisseur = Connaisseur
Cooler's Armored Squad = Brigade de Cooler
Cooler's Underling = Sous-fifre de Cooler
Courage = Courage
Coward = Lâche
Crane School = École de la Grue
Deficit Boost = Sursaut dans la défaite
Demonic Power = Puissance démoniaque
Demonic Ways = Voie démoniaque
Destroyer of the Universe = Destructeur de l'univers
Dismal Future = Sombre futur
Dodon Ray = Dodonpa
Energy Absorption = Absorption d'énergie
Evil Autocrats = Tyrans maléfiques
Experienced Fighters = Combattants expérimentés
Family Ties = Liens familiaux
Fear and Faith = Peur et foi
Fierce Battle = Combat acharné
Flee = Fuite
Formidable Enemy = Ennemi redoutable
Frieza's Army = Armée de Freezer
Frieza's Minion = Sbire de Freezer
Fused Fighter = Combattant fusionné
Fusion = Fusion
Fusion Failure = Fusion ratée
GT = GT
Galactic Warriors = Guerriers galactiques
Gaze of Respect = Regard respectueux
Gentleman = Gentleman
Godly Power = Puissance divine
Golden Warrior = Guerrier doré
Golden Z-Fighter = Combattant Z doré
Guidance of the Dragon Balls = Guidé par les Dragon Balls
Hardened Grudge = Rancune tenace
Hatred of Saiyans = Haine des Saiyans
Hero = Héros
Hero of Justice = Héros de la justice
High Compatibility = Grande compatibilité
Infighter = Corps à corps
Infinite Energy = Énergie infinie
Infinite Regeneration = Régénération infinie
Kamehameha = Kamehameha
Legendary Power = Puissance légendaire
Limit-Breaking Form = Forme ultime
Loyalty = Loyauté
Majin = Majin
Majin Resurrection Plan = Résurrection du Majin
Master of Magic = Maître de la magie
Mechanical Menaces = Menaces mécaniques
Messenger from the Future = Messager du futur
Metamorphosis = Métamorphose
Money Money Money = L'argent, l'argent
More Than Meets the Eye = Apparences trompeuses
Namekians = Nameks
New Frieza Army = Nouvelle armée de Freezer
Nightmare = Cauchemar
Organic Upgrade = Amélioration organique
Otherworld Warriors = Guerriers de l'au-delà
Over 9000 = Plus de 9000
Over in a Flash = En un éclair
Patrol = Patrouille
Penguin Village Adventure = Aventure au village Pingouin
Power Bestowed by God = Pouvoir accordé par Dieu
Prepared for Battle = Prêt au combat
Prodigies = Prodiges
RR Army = Armée du Ruban Rouge
Respect = Respect
Resurrection 'F' = La Résurrection de F
Revival = Résurrection
Royal Lineage = Lignée royale
Saiyan Pride = Fierté saiyan
Saiyan Roar = Rugissement saiyan
Saiyan Warrior Race = Race de guerriers saiyans
Scientist = Scientifique
Shadow Dragons = Dragons maléfiques
Shattering the Limit = Limites brisées
Shocking Speed = Vitesse foudroyante
Signature Pose = Pose fétiche
Solid Support = Soutien solide
Soul vs Soul = Âme contre âme
Speedy Retribution = Riposte éclair
Strength in Unity = L'union fait la force
Strongest Clan in Space = Clan le plus fort de l'espace
Super Saiyan = Super Saiyan
Super Strike = Super frappe
Super-God Combat = Combat super divin
Supreme Power = Pouvoir suprême
Supreme Warrior = Guerrier suprême
Tag Team of Terror = Duo de la terreur
Team Bardock = Équipe Bardock
Telekinesis = Télékinésie
Telepathy = Télépathie
The First Awakened = Premier éveillé
The Ginyu Force = Commando Ginyu
The Hera Clan = Clan Hera
The Incredible Adventure = L'incroyable aventure
The Innocents = Les innocents
The Saiyan Lineage = Lignée saiyan
The Wall Standing Tall = Le mur infranchissable
Thirst for Conquest = Soif de conquête
Tough as Nails = Dur à cuire
Tournament of Power = Tournoi du pouvoir
Transform = Transformation
Turtle School = École de la Tortue
Twin Terrors = Terribles jumeaux
Ultimate Lifeform = Forme de vie ultime
Universe's Most Malevolent = Le pire mal de l'univers
Warrior Gods = Dieux guerriers
Warriors of Universe 6 = Guerriers de l'Univers 6
World Tournament Champion = Champion du monde
World Tournament Reborn = Renouveau du championnat
Xenoverse = Xenoverse
Z Fighters = Combattants Z'''.split('\n'))

Q = r'⟦\d+⟧'
C = rf'({Q}(?:(?:, | or | and |, or ){Q})*)'
ICON = '◆'          # icône de type perdue dans le fichier source
EFF = r'(?=\s*(?:Ki\b|ATK|DEF|HP|chance|◆|damage))'

# Règles appliquées dans l'ordre (les formules longues d'abord).
RULES = [(re.compile(a, re.I), b) for a, b in [
 # --- cas particuliers d'abord ---
 (r'\bwhen facing only (\d+) enemy,? (?=starting)', r'when facing only \1 enemy '), (r',? ?\bwhen facing only (\d+) enemy\b(?! whose|, whose)', r' face à \1 seul ennemi'), (r'\bwhen facing (\d+) or more enemies', r'face à au moins \1 ennemis'),
 (r'\bactivated (?=face à)', 'activated '), (r'\bcan be activated (?=face à)', 'activable '),
 (r"\bat start of each turn \(Ki up to (\+?\d+) and ATK & DEF up to (\+?\d+%)\)", r"au début de chaque tour (jusqu'à Ki \1 et ATT et DÉF \2)"),
 (r'\bcounters? (?:normal attacks )?with (tremendous|enormous|ferocious|immense) power', r'contre-attaque avec une puissance ‹\1›'),
 (r'(?<=\d%) and contre-attaque', ' et contre-attaque'),
 (r'\bfuse with Mr\. Buu', 'fusionne avec M. Boo'), (r'\bexchanges with Majin Buu \(Good\)', 'échange avec Majin Boo (bon)'),
 (r'\bwith (?:a )?chance (?:to stun|of stunning) (?:the )?enemy', "avec une chance d'étourdir l'ennemi"), (r'\bwith a chance (?:to stun|of stunning) them', 'avec une chance de les étourdir'),
 (r'\bto enemy with (?:greater|more) power', "à l'ennemi avec plus de puissance"),
 (r'\bcharacter will be stunned', 'le personnage est étourdi'),
 (r"(?<!Category )(?<!Class )(?<!enemy )\ballies' (ATK & DEF|ATK|DEF) by (\d+%)", r"\1 des alliés +\2"),
 (r'(?<=\w )excluded\) on the team', "excluded) on the team"),
 (r"\b(raises|boosts) (ATK & DEF|ATK|DEF) by up to (\d+%)", r"jusqu'à +\3 de \2"),
 (r'\b(?:, each of which|that|which) has an? (rare|medium|high|great) chance (?:of|to) (?:it )?(?:becoming|become)(?: an?)? Super Attack', r' avec une ‹\1› de devenir une Super Attaque'),
 (r',? each of which has an? (rare|medium|high|great) chance (?:of|to) becom(?:ing|e) an? Super Attack', r', chacune avec une ‹\1› de devenir une Super Attaque'),
 (r'\b(rare|medium|high|great) chance of an additional (?=ATK|DEF|Ki)', r'‹\1› d\'obtenir en plus '),
 (r'\bmedium chance to evade', 'medium chance of evading'), (r'\b(high|great) chance to evade', r'\1 chance of evading'),
 (r'\bwith (?:an?|another) (Q) Category ally'.replace('Q', Q), r'when there is a \1 Category ally'),
 (r"allies’", "allies'"), (r"(Super|Extreme) Class' allies ", r"\1 Class allies' "),
 (r'\bplus an? (?=ATK|DEF|Ki)', 'plus an additional '), (r'\bplus additional\b', 'plus an additional'), (r'\)and\b', ') and'), (r'\band additional\b', 'and an additional'), (r'\bturnand\b', 'turn and'),
 (r'^supreme damage', 'causes supreme damage'),
 (r"(?<!all )(?<!Category )(?<!Class )(?<!Type )\ballies' (ATK & DEF|ATK|DEF) (\+\d+%?)", r"\1 des alliés \2"),
 (r"\braises (ATK|DEF) by (\d+%) and (ATK|DEF) by (\d+%)", r"\1 +\2 et \3 +\4"),
 (r'\bplus an additional damage reduction of (\d+%)', r'puis réduit encore les dégâts subis de \1'), (r'\ban additional damage reduction of (\d+%)', r'réduction supplémentaire des dégâts de \1'),
 (r'\bdamage received from normal attacks (-\d+%)', r'dégâts des attaques normales \1'),
 (r'\bwhen (?:attacking )?if\b', 'if'), (r'\bwhen facing multiple enemies', 'face à plusieurs ennemis'),
 (r'\bwhen the (?=target enemy)', 'when the '),
 (r"\b(?:when|if) the target enemy's Super Attack is sealed", "quand la Super Attaque de la cible est scellée"), (r"\bor the target enemy's Super Attack is sealed", "ou quand sa Super Attaque est scellée"),
 (r"\b(when|if) (?:the )?target enemy is in (Q) status".replace('Q', Q), r"quand la cible est dans l'état \2"),
 (r'\bper Ki Sphere with (\d+) or more', r'par sphère de Ki with \1 or more'), (r'\bper non-? ?◆? ?Ki Sphere obtained', 'par sphère de Ki d\'un autre type obtenue'),
 (r'\bper ◆ and ◆ Ki Sphere obtained', 'par sphère ◆ et ◆ obtenue'), (r'\bper Type Ki Sphere obtained \(◆ excluded\)', 'par sphère de Ki de type obtenue (sauf ◆)'),
 (r'\bif it is a ◆ Ki Sphere', "si c'est une sphère ◆"), (r'\bwith a ◆ Ki Sphere obtained', 'avec une sphère ◆ obtenue'),
 (r'\bwith each final blow delivered', 'à chaque coup final porté'), (r'\brecovers? HP with candy', 'récupère des PV grâce aux bonbons'),
 (r'\bwithin the same turn after evading an attack', 'dans le même tour après une esquive'),
 (r'\bstarting from the (\d+)(?:st|nd|rd|th) turn(?! from| after)', r'à partir du tour \1'), (r'\bstarting from the (\d+)(?:st|nd|rd|th) turn after (?:Evolution|Transformation)', r"à partir du \1e tour après l'évolution"),
 (r'\bfor (\d+) turns after the turn in which an attack was received', r'pendant \1 tours après un tour où il a reçu une attaque'),
 (r'\bat start of each turn \((.*?) up to (\+?\d+%?)\)', r'au début de chaque tour (\1 jusqu\'à \2)'),
 (r"\bat (?:the )?start of (?:the )?character's attacking turn", "au début de son tour d'attaque"),
 (r'\bwhen the character receives an attack', 'en recevant une attaque'),
 (r'\bevery time the character receives an attack (\d+) or more times in battle', r'à chaque fois qu\'il a reçu au moins \1 attaques dans le combat'),
 (r'\b(after|if|when) the character receives (?:an )?attacks? (\d+) or more times in battle', r'après avoir reçu au moins \2 attaques dans le combat'),
 (r'\b(after|when) the character performs (\d+) or more (Super Attack|attack)s in battle', lambda m: f"après au moins {m[2]} {'Super Attaques' if 'uper' in m[3] else 'attaques'} dans le combat"),
 (r"\bif HP is (\d+%) or less at", r'if HP is \1 or less at'),
 (r"\brevives with (\d+%) HP recovered when the character or an ally attacking in the same turn is KO'd", r"ressuscite avec \1 des PV si le personnage ou un allié attaquant dans le même tour est mis K.O."),
 (r'\bgreat chance of nullifying Unarmed Super Attacks directed at the character', 'très forte chance d\'annuler les Super Attaques à mains nues qui visent le personnage'),
 (r'\bper (Q) Category ally \(self excluded\) on the team'.replace('Q', Q), r"par allié de la catégorie \1 (lui-même exclu) dans l'équipe"),
 (r"(Q) Category (Super|Extreme) Class allies'? ".replace('Q', Q), r'alliés de classe \2 de la catégorie \1 : '),
 (r"(Q) \((.*?)(?:, etc\.)? excluded\)".replace('Q', Q), r'\1 (sauf \2)'),
 (r'\bwhen there is another (Q) ally attacking in the same turn'.replace('Q', Q), r'quand un autre allié \1 attaque dans le même tour'),
 (r"\b(?:when|if) (Q) or (Q) is on the team".replace('Q', Q), r"quand \1 ou \2 est dans l'équipe"), (r"\b(?:when|if) (Q) is on the team".replace('Q', Q), r"quand \1 est dans l'équipe"),
 (r'\bguard activated against all attacks', 'garde active contre toutes les attaques'), (r'\bfuses?\b', 'fusionne'), (r'\bperforms? Potara fusion', 'fusion Potara'), (r'\bassimilates?\b', 'assimile'), (r'\bcore appears\b', 'le noyau apparaît'),
 (r'\bchanges into a different battle suit', 'change de tenue de combat'), (r'\bdeactivates transformation', 'met fin à la transformation'), (r'\bexchanges? with (?=Q)'.replace('Q', Q), 'échange avec '),
 (r"\bwithin the turn activated,? all attacks become critical hits", 'pendant ce tour, toutes les attaques sont critiques'),
 (r"\bdelays a single targeted enemy's attack for (\d+) turns?", r"retarde l'attaque d'un ennemi ciblé pendant \1 tour"),
 (r'\bupon entering next attacking turn', "en entrant dans son prochain tour d'attaque"), (r'\bafter (?:the )?Transformation', 'après transformation'),
 (r',? starting from (?:the )?(?:character\'s )?next attacking turn', ', dès son prochain tour d\'attaque'), (r'\bat any time\b', 'à tout moment'), (r'\bcan be activated\b(?= at| when there)', 'activable'),
 (r'\bif all allies are (Super|Extreme) Class', r'si tous les alliés sont de classe \1'), (r'\bin battle$', 'en combat'),
 (r'(Q(?:(?:, | or | & )Q)*) Categories(?= Ki| HP| ATK)'.replace('Q', Q), r'catégories \1 :'), (r'(Q) Category or (Super|Extreme) Class(?= Ki| HP)'.replace('Q', Q), r'catégorie \1 ou classe \2 :'),
 (r'\ball Type(?= Ki)', 'all Types'),
 (r'\bto all enemies with a (rare|medium|high|great) chance (?:of stunning|to stun) them', r"à tous les ennemis avec une ‹\1› de les étourdir"),
 (r'\bwith a (rare|medium|high|great) chance (?:of stunning|to stun) all enemies', r"avec une ‹\1› d'étourdir tous les ennemis"),
 (r'\b(rare|medium|high|great) chance (?:of stunning|to stun) (?:the )?(?:attacked |target )?enemy', r"‹\1› d'étourdir l'ennemi"), (r'\bstuns the target enemy\b', "étourdit l'ennemi"),
 (r'\bthe rest of battle', 'le reste du combat'), (r'\bof his own\b', ''),
 # --- super attaques ---
 (r'\bCauses? (low|huge|extreme|mass|immense|supreme|colossal|mega-colossal|ultimate|super-ultimate|destructive) damage(?: to (?:the )?(?:enemy|enemies))?', r'inflige des dégâts ‹\1›'),
 (r'\bCauses? (low|huge|extreme|mass|immense|supreme|colossal|mega-colossal|ultimate|super-ultimate|destructive) damage to all enemies', r'inflige des dégâts ‹\1› à tous les ennemis'),
 (r'‹low›', 'faibles'), (r'‹huge›', 'énormes'), (r'‹destructive›', 'destructeurs'), (r'‹extreme›', 'extrêmes'), (r'‹mass›', 'massifs'), (r'‹immense›', 'immenses'), (r'‹supreme›', 'suprêmes'),
 (r'‹mega-colossal›', 'méga-colossaux'), (r'‹colossal›', 'colossaux'), (r'‹super-ultimate›', 'super-ultimes'), (r'‹ultimate›', 'ultimes'),
 (r'\bwith a (rare|medium|high|great) chance (?:of stunning|to stun) (?:the )?(?:attacked )?enemy', r'avec une ‹\1› d\'étourdir l\'ennemi'),
 (r'\b(?:has )?a (rare|medium|high|great) chance (?:of|to)\b', r'‹\1› de'),
 (r'\b(rare|medium|high|great) chance (?:of|to)\b', r'‹\1› de'),
 (r'\b(rare|medium|high|great) chance\b', r'‹\1›'),
 (r'\bwith a (?=‹)', 'avec une '), (r'(?<=,) (?=‹(?:rare|medium|high|great)›)', ' avec une '), (r'‹rare›', 'faible chance'), (r'‹medium›', 'chance moyenne'), (r'‹high›', 'forte chance'), (r'‹great›', 'très forte chance'),
 (r'\bmassively raises (.+?) temporarily', r'augmente massivement \1 temporairement'),
 (r'\bgreatly raises (.+?) temporarily', r'augmente fortement \1 temporairement'),
 (r"\ball allies'? (?=(?:Ki|ATK|DEF|HP|chance|damage))", 'tous les alliés : '),
 (r"\b(massively |greatly |)(raises|lowers) (allies' |all enemies' |attacked enemy's |enemy's |)(ATK & DEF|ATK|DEF)\b(?: by(?! up))?(?! up to| by up)", lambda m: ({'raises':'augmente','lowers':'réduit'}[m[2].lower()] + {'massively':' massivement','greatly':' fortement','':''}[m[1].lower().strip()] + ' ' + {'ATK & DEF':"l'ATT et la DÉF",'ATK':"l'ATT",'DEF':'la DÉF'}[m[4].upper()] + {"allies'":' des alliés',"all enemies'":' de tous les ennemis',"attacked enemy's":" de l'ennemi attaqué","enemy's":" de l'ennemi",'':''}[m[3].lower().strip()])),
 (r"\b(massively |greatly |)raises (Super|Extreme) Class allies' (ATK & DEF|ATK|DEF)(?: by)?", lambda m: {'massively':'augmente massivement ','greatly':'augmente fortement ','':'augmente '}[m[1].lower().strip()] + {'ATK & DEF':"l'ATT et la DÉF",'ATK':"l'ATT",'DEF':'la DÉF'}[m[3].upper()] + f" des alliés de classe {m[2]}"),
 (rf"\b(?:raises )?{C} Category allies' (ATK & DEF|ATK|DEF) by", r"augmente \2 des alliés de la catégorie \1 de"),
 (r'(?<=temporairement), raises\b', ', augmente'),
 (r'\bwhile sacrificing (\d+%) HP', r'en sacrifiant \1 des PV'), (r'\bsacrifices (\d+%) HP', r'sacrifie \1 des PV'),
 (r'\bstunning all enemies', 'étourdir tous les ennemis'), (r'\bstuns all enemies', 'étourdit tous les ennemis'), (r'\bto all enemies', 'à tous les ennemis'),
 (r'\bwith a temporary\b', 'avec temporairement une'),
 (r'(damage|supreme|colossal|immense), (?=‹)', r'\1 avec une '),
 (r'\bguarding all attacks', 'bloquer toutes les attaques'),
 (r'\bnullifying Ki Blast Super Attacks directed at the character', 'annuler les Super Attaques de type Ki qui visent le personnage'), (r'\bnullifies Ki Blast Super Attacks directed at the character', 'annule les Super Attaques de type Ki qui visent le personnage'),
 (r'\brandomly changing Ki Spheres of a certain Type (?:in)?to ◆ Ki Spheres', "changer au hasard les sphères de Ki d'un type en sphères ◆"),
 (r'\bafter the character receives attacks? (\d+) or more times in battle', r'après avoir reçu au moins \1 attaques dans le combat'),
 (r'\bafter performing (?:an? )?(\d+) or more (Super Attacks|attacks) (?:in|during) battle', lambda m: f"après au moins {m[1]} {'Super Attaques' if 'uper' in m[2] else 'attaques'} dans le combat"),
 (r'\bwhen facing only (\d+) enemy,? whose HP is (\d+%) or less', r'face à \1 seul ennemi dont les PV sont à \2 ou moins'),
 (r',? starting from (?:the )?next attacking turn', ', dès le prochain tour où il attaque'), (r'\bupon entering attacking turn', "en entrant dans son tour d'attaque"),
 (r"\b(Super|Extreme) Type allies' ", r'alliés de type \1 : '), (r'\bwhen team includes all five (Super|Extreme) Types', r"quand l'équipe réunit les cinq types \1"),
 (r'\beach time Ki rises by (\d+)', r'chaque fois que le Ki monte de \1'),
 (r'\breceives an additional\b', 'reçoit'), (r'\bKi \+(\d+) to (\d+) randomly', r'Ki +\1 à \2 au hasard'),
 (r'\badditional damage reduction of (\d+%)', r'réduction des dégâts de \1 supplémentaire'),
 (r'\(max(?:imum)? of (\d+%?)\)', r"(jusqu'à \1)"), (r'\bfor each attack performed', 'à chaque attaque effectuée'), (r'\bwith each attack evaded \(including Super Attacks?\)', 'à chaque attaque esquivée (Super Attaque comprise)'),
 (r'\beach of which has\b a', 'chacune avec une'), (r'\beach of which has\b', 'chacune avec une'),
 (r'\bdamage received from normal attacks (-\d+%)', r'dégâts des attaques normales \1'),
 (rf"\bwhen your team has {C} attacking in the same turn", r"quand \1 attaque dans le même tour"),
 (r'\bwhenever HP is', 'when HP is'), (r'\bdisables? rampage', 'annule la rage'),
 (r"\bdeliver the final blow to recover (\d+%) HP", r'porter le coup final récupère \1 des PV'),
 (r'\(Ki up to (\+?\d+) and ATK & DEF up to (\+?\d+%)\)', r"(jusqu'à Ki \1 et ATT et DÉF \2)"),
 (r'\bmaximum number of turning Giant Form (\+\d+) for all allies', r'nombre maximal de passages en forme géante \1 pour tous les alliés'),
 (r"\bseals (?:the )?(?:attacked )?(?:enemy's |that enemy's )?Super Attack", 'scelle la Super Attaque'),
 (r'\bstuns (?:the )?(?:attacked |target )?enemy', "étourdit l'ennemi"),
 (r'\bstunning (?:the )?(?:attacked )?enemy', "étourdir l'ennemi"), (r'\bsealing (?:the )?(?:attacked )?(?:enemy\'s )?Super Attack', 'sceller la Super Attaque'),
 # --- cibles ---
 (rf"\bfor characters who also belong to the {C} Category", r'pour les personnages appartenant aussi à la catégorie \1'),
 (rf"\bper {C} Category ally \(self excluded\) attacking in the same turn", r'par allié de la catégorie \1 (lui-même exclu) attaquant dans le même tour'),
 (rf"\bper {C} Category ally on the team \(self excluded\)", r'par allié de la catégorie \1 dans l\'équipe (lui-même exclu)'),
 (rf"\bper {C} Category ally attacking in the same turn", r'par allié de la catégorie \1 attaquant dans le même tour'),
 (rf"\bper (?:another )?{C} Category ally on the team", r"par allié de la catégorie \1 dans l'équipe"),
 (rf"\bper {C} Category enemy", r'par ennemi de la catégorie \1'),
 (rf"\b(?:when |and )?there (?:is )?another {C} Category ally attacking in the same turn", r'quand un autre allié de la catégorie \1 attaque dans le même tour'),
 (rf"\bwhen there (?:is )?an? {C} Category ally attacking in the same turn", r'quand un allié de la catégorie \1 attaque dans le même tour'),
 (rf"\bwhen there is another {C} Category ally on the team", r"quand un autre allié de la catégorie \1 est dans l'équipe"),
 (rf"\bwhen there is an? {C} Category ally on the team", r"quand un allié de la catégorie \1 est dans l'équipe"),
 (rf"\bwhen there are (\d+) or more {C} Category allies on the team", r"avec au moins \1 alliés de la catégorie \2 dans l'équipe"),
 (rf"\bwhen there are (\d+) or more {C} Category allies attacking in the same turn", r"quand au moins \1 alliés de la catégorie \2 attaquent dans le même tour"),
 (rf"\bwhen there are another (\d+) or more {C} Category allies on the team", r"avec au moins \1 autres alliés de la catégorie \2 dans l'équipe"),
 (rf"\bwhen there are (?:another )?(\d+) or more {C} Category allies attacking in the same turn", r"quand au moins \1 autres alliés de la catégorie \2 attaquent dans le même tour"),
 (rf"\bwhen there (?:is )?an? {C} Category enemy", r'face à un ennemi de la catégorie \1'),
 (rf"\bwhen (?:all allies|all allies on the team|the team members) (?:are in|belong to) the {C} Category", r'quand tous les alliés sont de la catégorie \1'),
 (rf"\bwhen all allies attacking in the same turn (?:are in|belong to) the {C} Category", r'quand tous les alliés attaquant dans le même tour sont de la catégorie \1'),
 (rf"\bwhen all allies attacking in the same turn are {C} characters", r'quand tous les alliés attaquant dans le même tour sont des \1'),
 (rf"\b(?:when|if) (?:your team has|there is) (an|another) ally (?:on the team )?whose name includes {C}(?: \((?:[^()]*) excluded\))? attacking in the same turn", lambda m: f"quand un {'autre ' if m[1].lower()=='another' else ''}allié dont le nom contient {m[2]} attaque dans le même tour"),
 (rf"\b(?:when|if) (?:your team has|there is) (an|another) ally whose name includes {C} on the team", lambda m: f"quand un {'autre ' if m[1].lower()=='another' else ''}allié dont le nom contient {m[2]} est dans l'équipe"),
 (rf"\bwhen there is an enemy whose name includes {C}", r'face à un ennemi dont le nom contient \1'),
 (rf"\bwhen the name of an enemy includes {C}", r"quand le nom d'un ennemi contient \1"),
 (rf"\bwhen the name of an ally who is attacking in the same turn or an enemy includes {C}", r"quand le nom d'un ennemi ou d'un allié attaquant dans le même tour contient \1"),
 (rf"\bwhen the name of an ally who is attacking in the same turn includes {C}", r"quand le nom d'un allié attaquant dans le même tour contient \1"),
 (r'\(([^()]*?)(?:, )?etc\.,? excluded\)', r'(\1, etc. exclus)'),
 (rf"\b(?:all )?{C} Category allies'?{EFF}", r'alliés de la catégorie \1 :'),
 (rf"{C} Category allies'?{EFF}", r'alliés de la catégorie \1 :'),
 (rf"{C} Category allies'?", r'alliés de la catégorie \1'),
 (rf"{C} Category enem(?:y|ies)'?s?{EFF}", r'ennemis de la catégorie \1 :'),
 (rf"\bwhen attacking (?:an? )?{C} Category enem(?:y|ies)", r'en attaquant un ennemi de la catégorie \1'),
 (rf"\bwhen (?:the )?target enemy is in (?:the )?{C} Category", r'quand la cible est de la catégorie \1'),
 (rf"\bwhen the target enemy is in ({Q}) status", r"quand la cible est dans l'état \1"),
 (rf"(?<!⟧ )\bor {C} Category{EFF}", r'ou catégorie \1 :'),
 (rf"{C} Category (or|and) ◆ Type{EFF}", lambda m: f"catégorie {m[1]} {'ou' if m[2].lower()=='or' else 'et'} type ◆ :"),
 (rf"{C} Category(?: characters'?)?{EFF}", r'catégorie \1 :'),
 (r"\b(Super|Extreme) Class allies'?" + EFF, r'alliés de classe \1 :'),
 (r"\b(Super|Extreme) Class enemies'?" + EFF, r'ennemis de classe \1 :'),
 (r"\bper (Super|Extreme) Class ally on the team", r"par allié de classe \1 dans l'équipe"),
 (r"\bper (Super|Extreme) Class ally attacking in the same turn", r"par allié de classe \1 attaquant dans le même tour"),
 (r"\bwhen attacking (?:an? )?(Super|Extreme) Class enem(?:y|ies)", r'en attaquant un ennemi de classe \1'),
 (r"\bwhen facing (?:an? )?(Super|Extreme) Class enem(?:y|ies)", r'face à un ennemi de classe \1'),
 (r"\bwhen there is an? (Super|Extreme) Class enemy", r'face à un ennemi de classe \1'),
 (r"\bwhen all allies attacking in the same turn are (Super|Extreme) Class", r'quand tous les alliés attaquant dans le même tour sont de classe \1'),
 (r"\bwhen all allies (?:on the team )?are (Super|Extreme) Class", r'quand tous les alliés sont de classe \1'),
 (r"\bwhen all allies attacking in the same turn are ◆ Type", r'quand tous les alliés attaquant dans le même tour sont de type ◆'),
 (r"\b(Super|Extreme) Class" + EFF, r'classe \1 :'),
 (r"\bwhen attacking (?:an? )?◆ Type enem(?:y|ies)", 'en attaquant un ennemi de type ◆'),
 (r"\bwhen there is an? ◆ Type enemy", 'face à un ennemi de type ◆'),
 (r"◆ Type enemies'?" + EFF, 'ennemis de type ◆ :'), (r"◆ Type allies'?" + EFF, 'alliés de type ◆ :'),
 (r'\bfor ◆ Type\b', 'pour le type ◆'),
 (r'◆((?:, ◆| & ◆| and ◆| or ◆)*) Type' + EFF, lambda m: 'type ◆' + m[1].replace('&', 'et').replace('and', 'et').replace('or', 'ou') + ' :'),
 (r"\ball Types'?" + EFF, 'tous types :'),
 (r"\b(?:all enemies|enemies)'" + EFF, 'tous les ennemis :'), (r"\battacked enemy's?" + EFF, "ennemi attaqué :"), (r"\btarget enemy's" + EFF, 'cible :'),
 (r'\bfor all allies', 'pour tous les alliés'),
 # --- sphères ---
 (r'\brandomly changes Ki Spheres of a certain Type \(◆ excluded\) (?:in)?to ◆ Ki Spheres', 'change au hasard les sphères de Ki d\'un type (sauf ◆) en sphères ◆'),
 (r'\brandomly changes Ki Spheres of a certain Type (?:in)?to ◆ Ki Spheres', 'change au hasard les sphères de Ki d\'un type en sphères ◆'),
 (r'\bchanges? all Ki Spheres (?:in)?to ◆ Ki Spheres', 'change toutes les sphères de Ki en sphères ◆'),
 (r'\bchanges? ◆((?: and ◆| & ◆|, ◆| or ◆)*) Ki Spheres (?:in)?to ◆ Ki Spheres', lambda m: 'change les sphères ◆' + m[1].replace('and', 'et').replace('&', 'et').replace('or', 'ou') + ' en sphères ◆'),
 (r'\b(?:per|for every) ◆ or ◆ Ki Sphere obtained', 'par sphère ◆ ou ◆ obtenue'),
 (r"\bper Ki Sphere of character's Type obtained", 'par sphère de Ki de son propre type obtenue'),
 (r'\b(?:per|for every) (?:Type )?◆ (?:Type )?Ki Spheres? obtained', 'par sphère ◆ obtenue'),
 (r'\b(?:per|for every) Type Ki Spheres? obtained', 'par sphère de Ki du même type obtenue'),
 (r'\b(?:per|for every) Rainbow Ki Spheres? obtained', 'par sphère de Ki arc-en-ciel obtenue'),
 (r'\b(?:per|for every) Ki Spheres? obtained', 'par sphère de Ki obtenue'),
 (r'\b(?:with|when) (\d+) or more ◆ or ◆ Ki Spheres? (?:are )?obtained', r'avec au moins \1 sphères ◆ ou ◆ obtenues'),
 (r'\b(?:with|when) (\d+) or more ◆ Ki Spheres? (?:are )?obtained', r'avec au moins \1 sphères ◆ obtenues'),
 (r'\b(?:with|when) (\d+) or more (?:Type )Ki Spheres? (?:are )?obtained', r'avec au moins \1 sphères de Ki du même type obtenues'),
 (r'\b(?:with|when) (\d+) or more Rainbow Ki Spheres? (?:are )?obtained', r'avec au moins \1 sphères de Ki arc-en-ciel obtenues'),
 (r'\b(?:with|when) (\d+) or more Ki Spheres? (?:are )?obtained', r'avec au moins \1 sphères de Ki obtenues'),
 (r'\bplus another additional Ki (\+\d+) if it is a ◆ Ki Sphere', r'puis Ki \1 de plus si c\'est une sphère ◆'),
 # --- conditions de déclenchement ---
 (r'\bCan be activated when\b', 'activable quand'), (r'\bCan be activated\b', 'activable'),
 (r'\bstarting from the (\d+)(?:st|nd|rd|th) turn from (?:the )?start of battle', r'à partir du tour \1 du combat'),
 (r'\bstarting from the turn in which the character performs the (\d+)(?:st|nd|rd|th) (Super Attack|attack) in battle', lambda m: f"dès le tour où le personnage effectue sa {m[1]}e {'Super Attaque' if 'uper' in m[2] else 'attaque'} du combat"),
 (r'\bstarting from the turn in which the character receives the (\d+)(?:st|nd|rd|th) attack in battle', r"dès le tour où le personnage reçoit sa \1e attaque du combat"),
 (r'\bfrom (?:the )?start of battle', 'dès le début du combat'),
 (r'\bfor (\d+) turns? from start of (?:turn|battle)', r'pendant \1 tours dès le début du tour'),
 (r'\bat (?:the )?start of (?:each |every )turn', 'au début de chaque tour'), (r'\bat (?:the )?start of (?:the )?turn', 'au début du tour'),
 (r'\bat (?:the )?end of (?:the )?turn (?:in which|when) (?:an |the )?attack was received', "à la fin d'un tour où il a reçu une attaque"),
 (r'\bat (?:the )?end of (?:each |the )?turn', 'à la fin du tour'),
 (r'\bwith each turn passed', 'à chaque tour écoulé'),
 (r'\bas the (\d+)(?:st|nd|rd|th)(?: or (\d+)(?:st|nd|rd|th))? attacker in a turn', lambda m: f"en attaquant en position {m[1]}" + (f" ou {m[2]}" if m[2] else '')),
 (r'\bif the character is the (\d+)(?:st|nd|rd|th)(?: or (\d+)(?:st|nd|rd|th))? attacker (?:at start of turn|in a turn)', lambda m: f"en attaquant en position {m[1]}" + (f" ou {m[2]}" if m[2] else '')),
 (r'\bwhen activating the Active Skill', "en activant la compétence active"),
 (r'\bwhen Ki is (\d+) or (?:more|above)', r'quand le Ki est à \1 ou plus'), (r'\bwhen Ki is (\d+)', r'quand le Ki est à \1'),
 (r'\b(when|if) HP is between (\d+%) and (\d+%)', r'quand les PV sont entre \2 et \3'),
 (r'\b(?:when|if) HP is (\d+%) or (?:more|above)', r'quand les PV sont à \1 ou plus'), (r'\b(?:when|if) HP is (\d+%) or (?:less|below)', r'quand les PV sont à \1 ou moins'),
 (r'\bHP is (\d+%) or (?:more|above)', r'les PV sont à \1 ou plus'), (r'\bHP is (\d+%) or (?:less|below)', r'les PV sont à \1 ou moins'),
 (r'\b(?:when|if) (?:the )?target enemy is stunned or sealed', 'quand la cible est étourdie ou scellée'),
 (r'\b(?:when|if) (?:the )?target enemy is stunned', 'quand la cible est étourdie'),
 (r'\bwhen (?:facing|there is) only (\d+) enemy', r'face à \1 seul ennemi'), (r'\bwhen (?:facing|there are) (\d+) or more enemies', r'face à au moins \1 ennemis'),
 (r'\bper existing enemy', 'par ennemi présent'),
 (r'\bwhen performing an Ultra Super Attack', "lors d'une Ultra Super Attaque"), (r'\bif it is an Ultra Super Attack', "si c'est une Ultra Super Attaque"),
 (r'\bwhen performing a Super Attack', "lors d'une Super Attaque"),
 (r'\bwith each Super Attack performed', 'à chaque Super Attaque effectuée'), (r'\bwith each attack performed', 'à chaque attaque effectuée'),
 (r'\bwith each attack received', 'à chaque attaque reçue'), (r'\bwith each attack evaded', 'à chaque attaque esquivée'),
 (r'\bwhen receiving (?:an )?attack', 'en recevant une attaque'),
 (r'\bwithin the same turn after receiving (?:an )?attack', "dans le même tour après avoir reçu une attaque"), (r'\bafter receiving (?:an )?attack', 'après avoir reçu une attaque'),
 (r'\bwithin the (?:same )?turn', 'dans le même tour'),
 (r'\bwhen attacking with\b', 'en attaquant avec'), (r'\bwhen attacking(?! an?\b)', 'en attaquant'), (r'\bwhen guard is activated', 'quand la garde est activée'),
 (r'\bwhen conditions are met', 'quand les conditions sont réunies'), (r'\bupon entry', 'à son entrée'),
 (r'\bfor (\d+) turns?', lambda m: f"pendant {m[1]} tour{'s' if int(m[1])>1 else ''}"),
 (r'\(once only\)', '(une seule fois)'), (r'\bonce only\b', 'une seule fois'), (r'\bonce within the turn', 'une fois dans le tour'),
 (r'\(up to (?:a maximum of )?([+-]?\d+%?)\)', r"(jusqu'à \1)"), (r'\(no more than ([+-]?\d+%?)\)', r"(jusqu'à \1)"),
 (r'\(self excluded\)', '(lui-même exclu)'),
 # --- effets ---
 (r'\(the (more|less) HP remaining, the greater the (stats|ATK|DEF|ATK & DEF) boost\)', lambda m: f"({'plus' if m[1].lower()=='more' else 'moins'} il reste de PV, plus le bonus est grand)"),
 (r'\bplus an additional (ATK|DEF|ATK & DEF) boost (?:by|of) up to (\d+%)', r"puis jusqu'à +\2 de \1 en plus"), (r'\band an additional (ATK|DEF) boost (?:by|of) up to (\d+%)', r"et jusqu'à +\2 de \1 en plus"),
 (r"\braises (ATK & DEF|ATK|DEF) by up to (\d+%)", r"jusqu'à +\2 de \1"),
 (r"\braises (ATK & DEF|ATK|DEF)", r"augmente \1"),
 (r"\bevading enemy's attacks? \(including Super Attacks?\)", "esquiver l'attaque ennemie (Super Attaque comprise)"), (r"\bevades? enemy's attacks? \(including Super Attacks?\)", "esquive l'attaque ennemie (Super Attaque comprise)"),
 (r"\bevading enemy's Super Attack and countering with tremendous power", "esquiver la Super Attaque ennemie et de contre-attaquer avec une puissance phénoménale"),
 (r"\bevading enemy's Super Attacks?", "esquiver la Super Attaque ennemie"), (r"\bevades enemy's Super Attacks?", "esquive la Super Attaque ennemie"),
 (r"\bevading enemy's attacks?", "esquiver l'attaque ennemie"), (r"\bevades enemy's attacks?", "esquive l'attaque ennemie"),
 (r'\bcounters? (?:enemy\'s )?(?:normal )?attacks? with (tremendous|enormous|ferocious|immense) power', r'contre les attaques normales avec une puissance ‹\1›'),
 (r'\bcountering (?:enemy\'s )?(?:normal )?attacks? with (tremendous|enormous|ferocious|immense) power', r'contrer les attaques normales avec une puissance ‹\1›'),
 (r'‹tremendous›', 'phénoménale'), (r'‹enormous›', 'énorme'), (r'‹ferocious›', 'féroce'), (r'‹immense›', 'immense'),
 (r'\blaunches an additional Super Attack', 'lance une Super Attaque supplémentaire'), (r'\blaunching an additional Super Attack', 'lancer une Super Attaque supplémentaire'),
 (r'\blaunches an additional attack (?:that|which) has ', 'lance une attaque supplémentaire avec une '), (r'\blaunches an additional attack', 'lance une attaque supplémentaire'),
 (r'\blaunching up to (\d+) additional attacks', r"lancer jusqu'à \1 attaques supplémentaires"), (r'\blaunches up to (\d+) additional attacks', r"lance jusqu'à \1 attaques supplémentaires"),
 (r'\blaunches (\d+) additional attacks', r"lance \1 attaques supplémentaires"), (r'\blaunching an additional attack', 'lancer une attaque supplémentaire'),
 (r'\b(?:it )?becom(?:ing|e) an? Super Attack', 'devenir une Super Attaque'), (r'\bbecoming Super Attack', 'devenir une Super Attaque'),
 (r'\bchance (?:of|to) (?:performing|perform) a critical hit', 'chance de coup critique'), (r'\bperform(?:ing)? a critical hit', 'porter un coup critique'), (r'\bperforms a critical hit', 'porte un coup critique'),
 (r'\bchance of evading\b', "chance d'esquiver"), (r'\bchance of\b', 'chance de'),
 (r'\b(?:and )?attacks being effective against all types', 'avoir des attaques efficaces contre tous les types'), (r'\battacks (?:are )?effective against all types', 'attaques efficaces contre tous les types'),
 (r"\b(?:nullifies|disables) (?:the )?(?:attacked )?enemy's guard", "annule la garde ennemie"), (r'\bguards all attacks', 'bloque toutes les attaques'),
 (r"\bdisables (?:the )?enemy's action once", "annule une fois l'action ennemie"), (r"\bforesees enemy's Super Attacks?", "anticipe la Super Attaque ennemie"), (r"\bforeseeing enemy's Super Attacks?", "anticiper la Super Attaque ennemie"),
 (r'\breduces? damage received by (\d+%)', r'réduit les dégâts subis de \1'), (r'\breducing damage received by (\d+%)', r'réduire les dégâts subis de \1'), (r'\bdamage received (-\d+%)', r'dégâts subis \1'), (r'\bdamage reduction rate', 'réduction des dégâts'),
 (r'\bfully recovers HP', 'restaure tous les PV'), (r'\brecovers? (\d+%) of (?:the )?damage dealt as HP', r'récupère \1 des dégâts infligés en PV'),
 (r'\brecovers? (\d+%?) HP', r'récupère \1 des PV'), (r'\brecovers HP with candy', 'récupère des PV grâce aux bonbons'),
 (r'\bweakens Regeneration', 'affaiblit la régénération'), (r'\bdisables Rampage', 'annule la rage'),
 (r'\bactivates (?:the )?Entrance Animation', "déclenche l'animation d'entrée"),
 (r'\bturns into Giant Ape', 'se transforme en singe géant'), (r'\bturns into Giant Form', 'prend sa forme géante'), (r'\b(?:transforms?)\b', 'se transforme'), (r'\bevolves?\b', 'évolue'),
 (r'\bexchanges? with another character', 'échange avec un autre personnage'), (r'\bPerforms Potara Fusion', 'fusion Potara'), (r'\bPerforms Fusion', 'fusionne'), (r'\bRages\b', 'entre en rage'),
 (r'\b(?:and )?in addition\b', 'de plus'),
 (r'\bplus an additional (?=lance|chance|faible|forte|très|sphère)', 'puis '), (r'\bplus an additional\b', 'puis'), (r'\bplus another additional\b', 'puis encore'), (r'\band an additional\b', 'et encore'), (r'\bplus a\b', 'puis'), (r', plus\b', ', puis'),
 # --- petits mots ---
 (r'\bATK & DEF\b|\bATK and DEF\b|\bATK, DEF\b', 'ATT et DÉF'), (r'\bHP & ATK\b|\bHP and ATK\b', 'PV et ATT'), (r'\bHP & DEF\b|\bHP and DEF\b', 'PV et DÉF'),
 (r'\bHP, ', 'PV, '), (r'\bATK\b', 'ATT'), (r'\bDEF\b', 'DÉF'), (r'\bHP\b', 'PV'), (r'\bUltra Super Attack\b', 'Ultra Super Attaque'), (r'\bSuper Attack\b', 'Super Attaque'),
 (r'\bExtreme\b', 'Extrême'), (r'(?<=[\w%⟧:◆)]),? and\b', ' et'), (r'^and\b', 'et'), (r'\bor when\b', 'ou quand'), (r'\bor\b', 'ou'), (r'&', 'et'), (r'\bper\b(?= (?:allié|ennemi))', 'par'),
]]
WORD = re.compile(r"[A-Za-zÀ-ÿ]+(?:-[A-Za-zÀ-ÿ]+)*")
VOCAB = set(w.lower() for w in WORD.findall("""Ki ATT DÉF PV Super Ultra Extrême et ou puis encore plus moins il reste bonus est grand le la les l d de du des un une à en par pour avec sur
 augmente réduit massivement fortement temporairement alliés tous ennemis ennemi attaqué quand autre allié dont nom contient attaque dans même tour équipe sa e Super Attaque effectue effectuée dès où
 personnage combat position attaquant pendant tours étourdir type catégorie classe au moins change sphères change toutes de phénoménale etc exclus"""))
import inspect
for _, b in RULES:
    if isinstance(b, str): VOCAB |= {w.lower() for w in WORD.findall(re.sub(r'\\\d|‹[^›]*›', ' ', b).replace("\\'", "'"))}
VOCAB -= set('low huge the when with of or more facing only enemy starting and additional an causes supreme damage if less at activated target all category ally allies there excluded on team is has had evading class atk def hp includes whose name same turn for that which by to in raises another attacking attack status medium high great'.split())

NBSP = '\u00a0'
def icons(s):
    """Dans le fichier source, les icônes de type ont disparu : on remet un repère ◆ là où il y en avait une."""
    s = re.sub(r'\[\d+\]', '', s); s = re.sub(r'(?<=[a-zF])(?=(?:Causes|Greatly raises|Massively raises|Raises|Immense damage) )', ' ; ', s)
    s = re.sub(r'\b(or|and|orall)(?=(?:Extreme|Super|all|All) )', r'\1 ', s); s = re.sub(r'\b(or|and)(?=")', r'\1 ', s)
    s = re.sub(r'(^|; ?|, | or | and | & |(?:^| )(?:or|and) )\s*Type(?= |$)', lambda m: m[1] + '◆ Type', s) if not s.startswith('◆') else s
    s = re.sub(r'(?<!Same )\b(or|and|&|,) ?Type(?= (?:Ki [+]|HP|ATK|DEF|allies|enem))', r'\1 ◆ Type', s)
    s = re.sub(r'\( excluded\)', '(◆ excluded)', s)
    s = re.sub(r'\b(or more|or|per|all|to|an?|are|changes?|and|for|every|obtained|,|&)  +(?=(?:Ki Sphere|Type|or |and |, |& ))', r'\1 ◆ ', s, flags=re.I)
    s = re.sub(r'\bto Ki Spheres', 'to ◆ Ki Spheres', s); s = re.sub(r'\b(Changes?) (?:◆ )?Ki Spheres(?! of)', r'\1 ◆ Ki Spheres', s, flags=re.I); s = re.sub(r'◆ (?=Ki Spheres of)', '', s)
    s = re.sub(r',,', ',', s).replace('◆ Types', '◆ Type'); s = re.sub(r'^, ', '', s); s = re.sub(r'(; ?), ', r'\1', s)
    s = re.sub(r"◆ Type(?= \(◆ excluded)", 'Type', s)
    return re.sub(r'\s+', ' ', s).replace(' ,', ',').strip()

def translate(s, names=None):
    """Renvoie (texte_fr ou None si une partie n'est pas couverte, restes)."""
    q = []
    def keep(m):
        t = m[1].strip().rstrip(','); q.append(CATS.get(t, t)); return f' ⟦{len(q)-1}⟧ '
    t = re.sub(r'"([^"]*)"', keep, s); t = re.sub(r'\s+', ' ', t).replace(' ,', ',').replace('( ', '(').replace(' )', ')').strip()
    out, rest = [], []
    for cl in re.split(r'\s*;\s*', t):
        if not cl or cl == '-': continue
        for r, b in RULES: cl = r.sub(b, cl)
        cl = re.sub(r'(⟦\d+⟧),? (?:or|ou) (?=⟦)', r'\1 ou ', cl)
        par = re.sub(r'⟦\d+⟧|\((?:[^()]*), etc\. exclus\)', ' ', cl)
        rest += [w for w in WORD.findall(par) if w.lower() not in VOCAB]
        cl = re.sub(r'\bde (?=[éeaâ])', "d'", cl); cl = re.sub(r'\s+', ' ', cl).replace(' ,', ',').strip()
        cl = re.sub(r'(?<=\d) ?%', NBSP + '%', cl); cl = re.sub(r' :(?= )', NBSP + ':', cl)
        cl = re.sub(r'\+ (?=\d)', '+', cl)
        cl = re.sub(r'\b(augmente(?: \w+ment)?|réduit(?: \w+ment)?) (ATT et DÉF|ATT|DÉF)\b', lambda m: f"{m[1]} {dict([('ATT et DÉF', "l'ATT et la DÉF"), ('ATT', "l'ATT"), ('DÉF', 'la DÉF')])[m[2]]}", cl)
        cl = re.sub(r"((?:augmente|réduit)[^,;+:]*?(?:ATT|DÉF)(?: des [^+,;:]*?| de tous les ennemis| de l'ennemi)?) \+?(\d+\u00a0%)", r'\1 de \2', cl)
        cl = re.sub(r',(?=[^\s\d])', ', ', cl); cl = re.sub(r'^puis (?!encore|réduit)', 'en plus, ', cl); cl = re.sub(r'^puis ', 'puis ', cl)
        for a, b in (("\\'", "'"), ('et puis ', 'et '), (', puis le bonus', ', plus le bonus'), ('une a chance', 'une chance'), ('chance de réduit', 'chance de réduire'), ('chance de ATT', "chance d'obtenir ATT"), ('chance de DÉF', "chance d'obtenir DÉF"), (' de ATT', " d'ATT"), ('et et ', 'et ')): cl = cl.replace(a, b)
        cl = re.sub(r'([Rr]écupère \d+) des PV', r'\1 PV', cl)
        out.append(cl[:1].upper() + cl[1:])
    fr = re.sub(r'⟦(\d+)⟧', lambda m: f'«{NBSP}{q[int(m[1])]}{NBSP}»', ' ; '.join(out))
    return (fr if not rest else None), rest

# --- noms de personnages (conventions de la version française : « Son Goku Super Saiyan (enfant) ») ---
FORMS = [(r'Legendary Super Saiyan', 'Super Saiyan légendaire'), (r'Super Saiyan God SS Evolved', 'Super Saiyan divin SS évolué'), (r'Super Saiyan God SS', 'Super Saiyan divin SS'),
         (r'Super Saiyan God', 'Super Saiyan divin'), (r'Super Full Power Saiyan 4 Limit Breaker', 'Super Saiyan 4 pleine puissance (Limit Breaker)'), (r'Super Full Power Saiyan 4', 'Super Saiyan 4 pleine puissance'),
         (r'Super Saiyan \d', None), (r'Super Saiyan', None), (r'Ultimate', 'ultime'), (r'Full Power', 'pleine puissance'), (r'Perfect', 'Parfait'), (r'Golden', 'doré'), (r'Orange', 'orange'), (r'Furious', 'furieux')]
NAMES = [(r'\bGrandpa Gohan\b', 'Grand-père Gohan'), (r'(?<!-)\b(Goku|Gohan|Goten)\b(?! Black| Jr| ?hanks)', r'Son \1'), (r'Grand-père Son Gohan', 'Grand-père Son Gohan'), (r'\bFrieza\b', 'Freezer'), (r'\bKrillin\b', 'Krilin'),
         (r'\bHercule\b', 'M. Satan'), (r'\bMajin Buu\b', 'Majin Boo'), (r'\bMr\. Buu\b', 'M. Boo'), (r'\bBuu\b', 'Boo'), (r'\bAndroids? #', 'C-'), (r'#(?=\d)', 'C-'), (r'\bTien\b', 'Ten Shin Han'), (r'\bChiaotzu\b', 'Chaozu'),
         (r'\bMaster Roshi\b', 'Tortue Géniale'), (r'\bVegito\b', 'Vegetto'), (r'\bTurles\b', 'Thalès'), (r'\bMinotia\b', 'Minoshia'), (r'\bHirudegarn\b', 'Hildegarn'), (r'\bLaunch\b', 'Lunch'), (r'\bKami\b', 'Dieu'), (r'\bSupreme Kai of Time\b', 'Kaio Shin du temps'), (r'\bSupreme Kai\b', 'Kaio Shin'),
         (r'\bKing Vegeta\b', 'Roi Vegeta'), (r'\bKing Cold\b', 'Roi Cold'), (r'\bTeam\b', 'Équipe'), (r'\bMasked Saiyan\b', 'Saiyan masqué'), (r'\bFasha\b', 'Seripa'), (r'\bRecoome\b', 'Recoom'), (r'\bBurter\b', 'Butta'), (r'\bGuldo\b', 'Guldo'), (r'\bHell Fighter\b', 'Combattant de l\'enfer')]
TAGS = {'Kid': 'enfant', 'Teen': 'jeune', 'Youth': 'enfant', 'Angel': 'ange', 'Future': 'futur', 'Giant Form': 'forme géante', 'Giant Ape': 'singe géant', 'Golden Giant Ape': 'singe géant doré', 'Final Form': 'forme finale', '1st Form': '1re forme', '2nd Form': '2e forme',
        '3rd Form': '3e forme', 'Perfect Form': 'forme parfaite', 'Full Power': 'pleine puissance', 'Good': 'bon', 'Pure Evil': 'mal absolu', 'Brainwashed': 'sous contrôle', 'Power Awakening': 'éveil de puissance', 'Elder': 'âgé', 'Candy': 'bonbon', 'Transformed': 'transformé', 'Fused': 'fusionné',
        'Wrathful': 'courroucé', 'Diamond': 'diamant', 'Honey': 'miel', 'Monaka Costume': 'costume de Monaka', 'Max Power': 'puissance maximale', 'Berserk': 'berserk'}
def name_fr(n):
    out = []
    for p in n.split(' & '):
        m = re.match(r'^(.*?)((?:\s*\([^()]*\))*)$', p); core, tags = m[1], m[2]
        suf = ''
        for rx, fr in FORMS:
            k = re.match(rf'^({rx}) (?=[A-Z])(?!SS|Saiyan)', core)
            if k: core = core[k.end():]; suf = ' ' + (fr or k[1]); break
        for rx, fr in NAMES: core = re.sub(rx, fr, core)
        tags = re.sub(r'\(([^()]*)\)', lambda k: f'({TAGS.get(k[1], k[1])})', tags)
        if 'Boo' in core: tags = tags.replace('(enfant)', '(petit)')
        out.append(core + suf + tags)
    return ' & '.join(out)
