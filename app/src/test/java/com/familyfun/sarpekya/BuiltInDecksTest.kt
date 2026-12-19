package com.familyfun.sarpekya

import com.familyfun.sarpekya.data.BuiltInDecks
import com.familyfun.sarpekya.data.FamilyStickers
import com.familyfun.sarpekya.model.CustomFamilyCard
import com.familyfun.sarpekya.model.DeckCategory
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class BuiltInDecksTest {

    @Test
    fun coreDecksPreserveExactCountsFromOriginalApk() {
        val core = BuiltInDecks.coreDecks
        assertEquals(11, core.size)
        val totalCards = core.sumOf { it.cards.size }
        assertEquals(434, totalCards)

        val toddler = core.filter { it.isToddler }
        assertEquals(3, toddler.size)
        assertEquals(28, core.first { it.id == "sounds" }.cards.size)
        assertEquals(32, core.first { it.id == "actions" }.cards.size)
        assertEquals(36, core.first { it.id == "home" }.cards.size)
        assertEquals(96, toddler.sumOf { it.cards.size })
    }

    @Test
    fun buildAllDecksIncludesOurFamilyAndMixEverything() {
        val custom = listOf(
            CustomFamilyCard(id = "1", word = "Dadi", hint = "Best stories", stickerKey = "heart"),
            CustomFamilyCard(id = "2", word = "Chintu", hint = "Little puppy", stickerKey = "star"),
        )
        val all = BuiltInDecks.buildAllDecks(custom)
        assertEquals(13, all.size)

        val family = all.first { it.id == BuiltInDecks.OUR_FAMILY_DECK_ID }
        assertEquals(2, family.cards.size)

        val mix = all.first { it.id == BuiltInDecks.MIX_DECK_ID }
        assertEquals(436, mix.cards.size)
    }

    @Test
    fun allCardsHaveNonBlankWordsAndValidDrawables() {
        BuiltInDecks.coreDecks.forEach { deck ->
            assertTrue("Deck ${deck.id} name blank", deck.name.isNotBlank())
            assertTrue("Deck ${deck.id} tip blank", deck.tip.isNotBlank())
            assertTrue("Deck ${deck.id} coverRes invalid", deck.coverRes != 0)
            deck.cards.forEach { card ->
                assertTrue("Card word blank in ${deck.id}", card.word.isNotBlank())
                assertTrue("Card drawable invalid for ${card.word}", card.drawableRes != 0)
            }
        }
        assertEquals(6, FamilyStickers.all.size)
    }

    @Test
    fun categoriesContainExpectedDeckCounts() {
        val all = BuiltInDecks.buildAllDecks(emptyList())
        assertEquals(3, all.count { it.category == DeckCategory.LITTLE_ONES })
        assertEquals(4, all.count { it.category == DeckCategory.KIDS })
        assertEquals(6, all.count { it.category == DeckCategory.FAMILY })
    }
}
