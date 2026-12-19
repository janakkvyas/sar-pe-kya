#!/usr/bin/env python3
"""Generate BuiltInDecks.kt deterministically from deck_manifest.json."""
import json
import os
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
MANIFEST = os.path.join(SCRIPT_DIR, "deck_manifest.json")
OUT_KT = os.path.join(
    PROJECT_ROOT,
    "app", "src", "main", "java", "com", "familyfun", "sarpekya", "data", "BuiltInDecks.kt",
)


def slug(s: str) -> str:
    s = s.lower()
    s = s.replace("'", "")
    s = re.sub(r"[^a-z0-9]+", "_", s)
    return s.strip("_")


def esc_kt(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$")


def category_for(deck_id: str) -> str:
    if deck_id in ("sounds", "actions", "home"):
        return "DeckCategory.LITTLE_ONES"
    if deck_id in ("toons", "school", "games", "songs"):
        return "DeckCategory.KIDS"
    return "DeckCategory.FAMILY"


def accent_for(deck_id: str) -> str:
    return {
        "sounds": "0xFFFFAE1A",
        "actions": "0xFFE82E7B",
        "home": "0xFF24B45E",
        "toons": "0xFF7048E8",
        "school": "0xFF00A7C4",
        "games": "0xFF1971C2",
        "songs": "0xFFAE3EC9",
        "food": "0xFFF59F00",
        "india": "0xFFD6336C",
        "ghar": "0xFFE8590C",
        "jobs": "0xFF2F9E44",
    }.get(deck_id, "0xFFFFAE1A")


def themed_drawable(deck_id: str, word: str, idx: int) -> str:
    w = word.lower()
    if deck_id == "toons":
        if any(k in w for k in ["bheem", "spider", "batman", "superman", "captain", "hulk", "wonder", "thor", "ninja", "hanuman", "krishna"]):
            return "card_toons_hero"
        if any(k in w for k in ["elsa", "harry", "mermaid", "cinderella", "genie", "tooth fairy", "olaf", "pinocchio"]):
            return "card_toons_magic"
        if any(k in w for k in ["peppa", "tom and jerry", "bluey", "pikachu", "mickey", "simba", "panda", "masha", "bugs", "donald", "mowgli"]):
            return "card_toons_animal"
        if any(k in w for k in ["doraemon", "paw patrol", "scooby", "dora", "woody", "baby shark", "shinchan"]):
            return "card_toons_buddy"
        if any(k in w for k in ["mcqueen", "dinosaur", "minion", "oggy"]):
            return "card_toons_adventure"
        return "card_toons_comedy"

    if deck_id == "school":
        if any(k in w for k in ["teacher", "principal", "bell", "assembly", "blackboard", "raising", "sleeping", "monitor", "outside", "parent"]):
            return "card_school_classroom"
        if any(k in w for k in ["homework", "test", "pencil", "pen", "bag", "maths", "science", "notebook", "report", "library", "handwriting", "map", "geometry", "eraser", "rank", "computer"]):
            return "card_school_books"
        if any(k in w for k in ["tiffin", "lunch", "water bottle"]):
            return "card_school_lunch"
        if any(k in w for k in ["pt period", "sports", "free period", "summer", "picnic"]):
            return "card_school_sports"
        if any(k in w for k in ["bus", "uniform", "late", "stomach", "best friend"]):
            return "card_school_bus"
        return "card_school_art"

    if deck_id == "games":
        if "cricket" in w:
            return "card_games_cricket"
        if any(k in w for k in ["carrom", "ludo", "snakes", "chess", "puzzle", "musical", "video", "antakshari"]):
            return "card_games_board"
        if any(k in w for k in ["football", "basketball", "tennis", "table tennis", "hockey", "catch", "bowling", "dart"]):
            return "card_games_ball"
        if any(k in w for k in ["race", "skipping", "cycling", "swimming", "boxing", "skating", "cartwheel", "climbing", "archery"]):
            return "card_games_race"
        if any(k in w for k in ["lattoo", "kanche", "lagori", "stapu", "kabaddi", "kho", "chhupan", "pakdam", "stone paper", "statue"]):
            return "card_games_traditional"
        return "card_games_outdoor"

    if deck_id == "songs":
        if any(k in w for k in ["twinkle", "chanda", "rain rain", "humpty", "row row", "let it go"]):
            return "card_songs_lullaby"
        if any(k in w for k in ["machli", "shark", "morni", "macdonald", "sheep", "bandar", "spider", "monkey", "hathi", "titli", "lamb", "nagin"]):
            return "card_songs_animals"
        if any(k in w for k in ["jingle", "om jai", "happy birthday"]):
            return "card_songs_festive"
        if any(k in w for k in ["bus", "rail", "lakdi", "jack and jill"]):
            return "card_songs_travel"
        if any(k in w for k in ["jana gana", "sare jahan", "chak de"]):
            return "card_songs_patriotic"
        return "card_songs_party"

    if deck_id == "food":
        if any(k in w for k in ["samosa", "pani puri", "pav bhaji", "bhel", "bhutta", "vada pav", "frankie", "chole"]):
            return "card_food_street"
        if any(k in w for k in ["jalebi", "laddoo", "aamras", "ice cream", "kulfi", "chocolate", "gulab", "kheer", "cake", "chikki", "puran poli"]):
            return "card_food_sweets"
        if any(k in w for k in ["dosa", "idli", "curd rice"]):
            return "card_food_south"
        if any(k in w for k in ["chai", "nariyal", "lassi", "nimbu"]):
            return "card_food_drinks"
        if any(k in w for k in ["maggi", "popcorn", "pizza", "sandwich", "fries", "noodles", "khakhra", "papad", "dhokla"]):
            return "card_food_snacks"
        return "card_food_meal"

    if deck_id == "india":
        if any(k in w for k in ["diwali", "rangoli", "fuljhadi", "aarti", "mandir", "christmas", "santa", "eid", "lohri"]):
            return "card_india_lights"
        if any(k in w for k in ["holi", "pichkari", "uttarayan", "balloon"]):
            return "card_india_colors"
        if any(k in w for k in ["taj mahal", "independence", "chandrayaan", "train", "auto", "match"]):
            return "card_india_landmarks"
        if any(k in w for k in ["peacock", "tiger", "monsoon", "himalaya", "beach", "pongal"]):
            return "card_india_nature"
        if any(k in w for k in ["raksha", "garba", "ganesh", "dahi", "dhol", "shaadi", "baraat", "prasad", "birthday", "mela", "dussehra", "bollywood"]):
            return "card_india_celebration"
        return "card_india_culture"

    if deck_id == "ghar":
        if any(k in w for k in ["cooking", "cooker", "milk", "spicy", "sabzi", "doodhwala", "cake"]):
            return "card_ghar_kitchen"
        if any(k in w for k in ["remote", "mosquito", "doorbell", "tv", "toys", "nap", "sofa", "not to hear", "jhadu"]):
            return "card_ghar_livingroom"
        if any(k in w for k in ["snoring", "bath", "sock", "geyser", "clothes", "waking", "five more", "champi", "haircut", "tooth"]):
            return "card_ghar_morning"
        if any(k in w for k in ["dadi", "video call", "bedtime", "selfie", "baby", "guests", "cheese", "gift", "clothes"]):
            return "card_ghar_family"
        if any(k in w for k in ["light chali", "ac too cold", "lizard", "cockroach", "injection"]):
            return "card_ghar_drama"
        return "card_ghar_outing"

    if deck_id == "jobs":
        if any(k in w for k in ["doctor", "police", "firefighter", "soldier", "builder", "dentist", "traffic", "safai", "yoga"]):
            return "card_jobs_helpers"
        if any(k in w for k in ["sabziwala", "doodhwala", "auto", "delivery", "ice cream", "shopkeeper", "bus conductor", "farmer"]):
            return "card_jobs_street"
        if any(k in w for k in ["dancer", "singer", "painter", "photographer", "magician", "joker", "jadugar", "film hero", "news", "teacher", "cricketer"]):
            return "card_jobs_creative"
        if any(k in w for k in ["pilot", "astronaut", "computer", "mechanic"]):
            return "card_jobs_adventure"
        if any(k in w for k in ["raja", "rani", "judge", "pehelwan"]):
            return "card_jobs_royal"
        return "card_jobs_daily"

    return "card_family_star"


def main() -> None:
    decks = json.load(open(MANIFEST, "r", encoding="utf-8"))
    # Order nicely: Little ones first, then Kids, then Family
    order = ["sounds", "actions", "home", "toons", "school", "games", "songs", "food", "india", "ghar", "jobs"]
    by_id = {d["id"]: d for d in decks}
    ordered = [by_id[i] for i in order]

    lines = [
        "package com.familyfun.sarpekya.data",
        "",
        "import androidx.annotation.DrawableRes",
        "import com.familyfun.sarpekya.R",
        "import com.familyfun.sarpekya.model.CardItem",
        "import com.familyfun.sarpekya.model.CustomFamilyCard",
        "import com.familyfun.sarpekya.model.DeckCategory",
        "import com.familyfun.sarpekya.model.DeckInfo",
        "",
        "data class FamilyStickerOption(",
        "    val key: String,",
        "    val label: String,",
        "    @DrawableRes val drawableRes: Int,",
        ")",
        "",
        "object FamilyStickers {",
        "    val all: List<FamilyStickerOption> = listOf(",
        '        FamilyStickerOption("star", "Star", R.drawable.card_family_star),',
        '        FamilyStickerOption("heart", "Heart", R.drawable.card_family_heart),',
        '        FamilyStickerOption("home", "Home", R.drawable.card_family_home),',
        '        FamilyStickerOption("cake", "Cake", R.drawable.card_family_cake),',
        '        FamilyStickerOption("car", "Car", R.drawable.card_family_car),',
        '        FamilyStickerOption("trophy", "Trophy", R.drawable.card_family_trophy),',
        "    )",
        "",
        "    @DrawableRes",
        "    fun drawableFor(key: String): Int =",
        "        all.firstOrNull { it.key == key }?.drawableRes ?: R.drawable.card_family_star",
        "}",
        "",
        "object BuiltInDecks {",
        '    const val MIX_DECK_ID = "mix"',
        '    const val OUR_FAMILY_DECK_ID = "our_family"',
        "",
        "    val coreDecks: List<DeckInfo> = listOf(",
    ]

    for d in ordered:
        did = d["id"]
        lines.append("        DeckInfo(")
        lines.append(f'            id = "{did}",')
        lines.append(f'            name = "{esc_kt(d["name"])}",')
        lines.append(f'            tip = "{esc_kt(d["tip"])}",')
        lines.append(f"            category = {category_for(did)},")
        lines.append(f"            isToddler = {'true' if d['isToddler'] else 'false'},")
        lines.append(f"            coverRes = R.drawable.cover_{did},")
        lines.append(f"            accentHex = {accent_for(did)},")
        lines.append("            cards = listOf(")
        for idx, c in enumerate(d["cards"], start=1):
            word = c["word"]
            hint = c["hint"]
            if d["isToddler"]:
                res_name = f"card_{did}_{idx:02d}_{slug(word)}"
            else:
                res_name = themed_drawable(did, word, idx)
            if hint:
                lines.append(f'                CardItem("{esc_kt(word)}", "{esc_kt(hint)}", R.drawable.{res_name}),')
            else:
                lines.append(f'                CardItem("{esc_kt(word)}", null, R.drawable.{res_name}),')
        lines.append("            ),")
        lines.append("        ),")

    lines += [
        "    )",
        "",
        "    fun buildAllDecks(customCards: List<CustomFamilyCard>): List<DeckInfo> {",
        "        val familyCardItems = customCards.map { custom ->",
        "            CardItem(",
        "                word = custom.word,",
        "                hint = custom.hint.ifBlank { null },",
        "                drawableRes = FamilyStickers.drawableFor(custom.stickerKey),",
        "            )",
        "        }",
        "        val allCards = coreDecks.flatMap { it.cards } + familyCardItems",
        "",
        "        val ourFamilyDeck = DeckInfo(",
        "            id = OUR_FAMILY_DECK_ID,",
        '            name = "Our Family",',
        '            tip = "Inside jokes, names & memories",',
        "            category = DeckCategory.FAMILY,",
        "            isToddler = false,",
        "            coverRes = R.drawable.cover_our_family,",
        "            accentHex = 0xFFE82E7B,",
        "            cards = familyCardItems,",
        "            isCustom = true,",
        "        )",
        "        val mixDeck = DeckInfo(",
        "            id = MIX_DECK_ID,",
        '            name = "Mix Everything",',
        '            tip = "Every deck shuffled together!",',
        "            category = DeckCategory.FAMILY,",
        "            isToddler = false,",
        "            coverRes = R.drawable.cover_mix,",
        "            accentHex = 0xFF00A7C4,",
        "            cards = allCards,",
        "            isMix = true,",
        "        )",
        "        return coreDecks + listOf(ourFamilyDeck, mixDeck)",
        "    }",
        "}",
        "",
    ]

    os.makedirs(os.path.dirname(OUT_KT), exist_ok=True)
    with open(OUT_KT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {OUT_KT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
