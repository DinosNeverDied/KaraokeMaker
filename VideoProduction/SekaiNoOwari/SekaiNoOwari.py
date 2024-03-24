from BilingualVerse import BilingualVerse
from TermTranslation import *

Verses = [
    BilingualVerse(
        "Yowasa wo mikata ni tsuketa boku wa",
        "I made weakness an ally",
        [
            TermTranslation("Yowasa", "weakness"),
            TermTranslation("mikata", "an ally"),
            TermTranslation("tsuketa", "made"),
            TermTranslation("boku", "I"),
        ],
    ),
    BilingualVerse(
        "Dare yori mo takaku toberu no dakara",
        "Therefore I soar higher than anybody else",
        [
            TermTranslation("Dare", "Anybody"),  # Who
            TermTranslation("yori", "than"),
            TermTranslation("mo", "else"),
            TermTranslation("takaku", "higher"),
            TermTranslation("toberu", "soar"),  # sich erheben
            TermTranslation("dakara", "Because"),  # So/therefore
        ],
    ),
    BilingualVerse(
        "Konna tokoro de tomattetara",
        "If staying in a place like this",
        [
            TermTranslation("Konna", "like this"),
            TermTranslation("tokoro", "place"),
            TermTranslation("tomattetara", "If staying"),
        ],
    ),
    BilingualVerse(
        "Nakushita mono ga kagayakanaku naru",
        "The lost things will not shine",
        [
            TermTranslation("Nakushita", "lost"),
            TermTranslation("mono", "things"),
            TermTranslation("kagayakanaku", "not shine"),
            TermTranslation("naru", "will"),
        ],
    ),
    # Verse 2
    BilingualVerse(
        "Kimi ga dokoka mayotta toki ni",
        "At times you got lost somewhere",
        [
            TermTranslation("Kimi", "you"),
            TermTranslation("dokoka", "somewhere"),
            TermTranslation("mayotta", "got lost"),
            TermTranslation("toki", "At times"),
        ],
    ),
    BilingualVerse(
        "Boku no kokoro mo samayotteitara",
        "If my heart was also wandering",
        [
            TermTranslation("Boku", "my"),
            TermTranslation("kokoro", "heart"),
            TermTranslation("mo", "also"),
            TermTranslation("samayotteitara", "If was wandering"),
        ],
    ),
    BilingualVerse(
        "Mitsukete agerarenain da",
        "I can't help you find it",
        [
            TermTranslation("Mitsukete", "find"),
            TermTranslation("agerarenain", "can't help you"),
        ],
    ),
    BilingualVerse(
        "Yasashisa dake janaku sono tsuyosa mo",
        "Isn't it just kindness but also strength",
        [
            TermTranslation("Yasashisa", "kindness"),
            TermTranslation("dake", "just"),
            TermTranslation("janaku", "Isn't it"),  # is not
            #   Translation("sono", "that"),
            TermTranslation("tsuyosa", "strength"),
            TermTranslation("mo", "also"),
        ],
    ),
    # Pre-Chorus
    BilingualVerse(
        "Wakatterun da",
        "I know",
        [
            TermTranslation("Wakatterun", "know"),
        ],
    ),
    BilingualVerse(
        "Yoake no toki sa",
        "It's the time of a dawn",
        [
            TermTranslation("Yoake", "dawn"),
            TermTranslation("toki", "time"),
            TermTranslation("no", "of"),
        ],
    ),
    # [Chorus]
    BilingualVerse(
        "Saikou toutatsuten ni made",
        "Until the highest point of reach",
        [
            TermTranslation("Saikou", "highest"),
            TermTranslation("toutatsuten", "point of reach"),
            TermTranslation("made", "until"),
        ],
    ),
    BilingualVerse(
        "Ikki ni kakenukete yuku kara yeah",
        "Because I proceed dashing through in one go, yeah",
        [
            TermTranslation("Ikki", "in one go"),
            TermTranslation("kakenukete", "dashing through"),
            TermTranslation("yuku", "proceed"),
            TermTranslation("kara", "Because"),
        ],
    ),
    BilingualVerse(
        "Mahi shite waratterun darou",
        "I guess you are numbed laughing",
        [
            TermTranslation("Mahi", "numbed"),
            TermTranslation("shite", "are"),
            TermTranslation("waratterun", "laughing"),
            TermTranslation("darou", "I guess"),
        ],
    ),
    BilingualVerse(
        "Ano hibi no itami mo kako dakara tabun",
        "So those days of pain are also likely in the past",
        [
            TermTranslation("Ano", "Those"),
            TermTranslation("hibi", "days"),
            TermTranslation("no", "of"),
            TermTranslation("itami", "pain"),
            TermTranslation("mo", "also"),
            TermTranslation("kako", "past"),
            TermTranslation("dakara", "so"),
            TermTranslation("tabun", "likely"),
        ],
    ),
    BilingualVerse(
        "Sekai wo teki ni shi nagara",
        "While making the world an enemy",
        [
            TermTranslation("Sekai", "world"),
            TermTranslation("teki", "enemy"),
            TermTranslation("shi", "making"),
            TermTranslation("nagara", "While"),
        ],
    ),
    BilingualVerse(
        "Kuzuresou na ashi de fumitodomaru yeah",
        "Stay on my legs that are about to collapse",
        [
            TermTranslation("Kuzuresou", "about to collapse"),
            TermTranslation("ashi", "legs"),
            TermTranslation("fumitodomaru", "Stay on"),
        ],
    ),
    BilingualVerse(
        "Ato sukoshi dake ugoite kure",
        "Please only move a bit more",
        [
            TermTranslation("Ato", "more"),
            TermTranslation("sukoshi", "a bit"),
            TermTranslation("dake", "only"),
            TermTranslation("ugoite", "move"),
            TermTranslation("kure", "please"),
        ],
    ),
    BilingualVerse(
        "Saa, fukkatsu da mezame no toki ga kita ima",
        "Well now, the time of revival and awakening has come",
        [
            TermTranslation("Saa", "Well now"),
            TermTranslation("fukkatsu", "revival"),
            TermTranslation("mezame", "awakening"),
            TermTranslation("no", "of"),
            TermTranslation("toki", "time"),
            TermTranslation("kita", "has come"),
        ],
    ),
    BilingualVerse(
        "Saa, fukkatsu da mezame no toki ga kita ima",
        "Well now, the time of revival and awakening has come",
        [
            TermTranslation("Saa", "Well now"),
            TermTranslation("fukkatsu", "revival"),
            TermTranslation("mezame", "awakening"),
            TermTranslation("no", "of"),
            TermTranslation("toki", "time"),
            TermTranslation("kita", "has come"),
        ],
    ),
]
