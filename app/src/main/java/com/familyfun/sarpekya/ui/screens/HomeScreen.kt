package com.familyfun.sarpekya.ui.screens

import androidx.compose.animation.animateColorAsState
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.snapping.rememberSnapFlingBehavior
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Edit
import androidx.compose.material.icons.rounded.EmojiEvents
import androidx.compose.material.icons.rounded.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.R
import com.familyfun.sarpekya.model.DeckFilter
import com.familyfun.sarpekya.model.DeckInfo
import com.familyfun.sarpekya.ui.components.AnimatedMascot
import com.familyfun.sarpekya.ui.components.PillIconButton
import com.familyfun.sarpekya.ui.components.SparkleBackground
import com.familyfun.sarpekya.ui.theme.Baloo2FontFamily
import com.familyfun.sarpekya.ui.theme.DeepInk
import com.familyfun.sarpekya.ui.theme.IndigoBg
import com.familyfun.sarpekya.ui.theme.IndigoSoft
import com.familyfun.sarpekya.ui.theme.IndigoSurface
import com.familyfun.sarpekya.ui.theme.LeafGreen
import com.familyfun.sarpekya.ui.theme.Marigold
import com.familyfun.sarpekya.ui.theme.NunitoFontFamily
import com.familyfun.sarpekya.ui.theme.RaniMagenta
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import com.familyfun.sarpekya.ui.theme.WarmWhite

@Composable
fun HomeScreen(
    decks: List<DeckInfo>,
    selectedFilter: DeckFilter,
    bestScores: Map<String, Int>,
    onSelectFilter: (DeckFilter) -> Unit,
    onSelectDeck: (String) -> Unit,
    onOpenSettings: () -> Unit,
    onOpenOurFamilyEditor: () -> Unit,
) {
    val listState = rememberLazyListState()
    val snapBehavior = rememberSnapFlingBehavior(lazyListState = listState)

    LaunchedEffect(selectedFilter) {
        listState.scrollToItem(0)
    }

    SparkleBackground {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(top = 14.dp, bottom = 14.dp),
        ) {
            // Top bar with Golu, title, and settings button
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 24.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween,
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    AnimatedMascot(
                        drawableRes = R.drawable.mascot_home,
                        contentDescription = "Golu waving hello",
                        modifier = Modifier.size(60.dp),
                        bobAmplitudeDp = 3.5f,
                    )
                    Spacer(Modifier.width(10.dp))
                    Column {
                        Text(
                            text = "Sar Pe Kya?",
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.ExtraBold,
                            fontSize = 30.sp,
                            lineHeight = 30.sp,
                            color = Marigold,
                        )
                        Text(
                            text = "Hold on forehead · Family acts · You guess!",
                            fontFamily = NunitoFontFamily,
                            fontWeight = FontWeight.SemiBold,
                            fontSize = 13.sp,
                            color = SoftPeriwinkle,
                        )
                    }
                }

                // Filter chips centered-right
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    DeckFilter.entries.forEach { filter ->
                        val selected = filter == selectedFilter
                        val bg by animateColorAsState(
                            if (selected) Marigold else IndigoSurface,
                            label = "filterBg",
                        )
                        val fg by animateColorAsState(
                            if (selected) DeepInk else WarmWhite,
                            label = "filterFg",
                        )
                        Box(
                            modifier = Modifier
                                .clip(RoundedCornerShape(99.dp))
                                .background(bg)
                                .border(
                                    width = 1.5.dp,
                                    color = if (selected) Marigold else IndigoSoft,
                                    shape = RoundedCornerShape(99.dp),
                                )
                                .clickable { onSelectFilter(filter) }
                                .padding(horizontal = 14.dp, vertical = 8.dp),
                            contentAlignment = Alignment.Center,
                        ) {
                            Text(
                                text = filter.label,
                                fontFamily = Baloo2FontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 14.sp,
                                color = fg,
                            )
                        }
                    }
                }

                PillIconButton(onClick = onOpenSettings) {
                    Icon(
                        imageVector = Icons.Rounded.Settings,
                        contentDescription = "Settings",
                        tint = Marigold,
                        modifier = Modifier.size(20.dp),
                    )
                    Text(
                        text = "Settings",
                        fontFamily = Baloo2FontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 14.sp,
                        color = WarmWhite,
                    )
                }
            }

            Spacer(Modifier.height(10.dp))

            // Swipeable snapping row of large 3:4 illustrated deck covers
            LazyRow(
                state = listState,
                flingBehavior = snapBehavior,
                contentPadding = PaddingValues(horizontal = 24.dp, vertical = 6.dp),
                horizontalArrangement = Arrangement.spacedBy(18.dp),
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(1f),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                items(decks, key = { it.id }) { deck ->
                    DeckCoverCard(
                        deck = deck,
                        bestScore = bestScores[deck.id] ?: 0,
                        onClick = { onSelectDeck(deck.id) },
                        onEditClick = if (deck.isCustom) onOpenOurFamilyEditor else null,
                    )
                }
            }
        }
    }
}

@Composable
private fun DeckCoverCard(
    deck: DeckInfo,
    bestScore: Int,
    onClick: () -> Unit,
    onEditClick: (() -> Unit)?,
) {
    val shape = RoundedCornerShape(24.dp)
    Box(
        modifier = Modifier
            .fillMaxHeight(0.96f)
            .aspectRatio(0.75f) // exact 3:4 storybook cover
            .shadow(10.dp, shape, ambientColor = Color.Black, spotColor = Color.Black)
            .clip(shape)
            .background(IndigoSurface)
            .border(
                width = 2.5.dp,
                color = Color(deck.accentHex).copy(alpha = 0.72f),
                shape = shape,
            )
            .clickable(onClick = onClick),
    ) {
        Image(
            painter = painterResource(deck.coverRes),
            contentDescription = deck.name,
            contentScale = ContentScale.Crop,
            modifier = Modifier.fillMaxSize(),
        )

        // Subtle dark scrim along bottom 35% so title & badges pop cleanly
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .fillMaxHeight(0.42f)
                .align(Alignment.BottomCenter)
                .background(
                    Brush.verticalGradient(
                        colors = listOf(Color.Transparent, IndigoBg.copy(alpha = 0.88f), IndigoBg.copy(alpha = 0.96f)),
                    ),
                ),
        )

        // Top badges
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(10.dp)
                .align(Alignment.TopCenter),
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically,
        ) {
            when {
                deck.isToddler -> BadgePill(text = "No timer", bg = LeafGreen, fg = WarmWhite)
                deck.isMix -> BadgePill(text = "All-in-One", bg = Marigold, fg = DeepInk)
                deck.isCustom -> BadgePill(text = "Custom", bg = RaniMagenta, fg = WarmWhite)
                else -> Spacer(Modifier.width(1.dp))
            }

            if (bestScore > 0) {
                Row(
                    modifier = Modifier
                        .clip(RoundedCornerShape(99.dp))
                        .background(IndigoBg.copy(alpha = 0.85f))
                        .border(1.dp, Marigold.copy(alpha = 0.8f), RoundedCornerShape(99.dp))
                        .padding(horizontal = 8.dp, vertical = 4.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(3.dp),
                ) {
                    Icon(
                        imageVector = Icons.Rounded.EmojiEvents,
                        contentDescription = null,
                        tint = Marigold,
                        modifier = Modifier.size(13.dp),
                    )
                    Text(
                        text = "$bestScore",
                        fontFamily = Baloo2FontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 12.sp,
                        color = Marigold,
                    )
                }
            } else if (onEditClick != null) {
                Row(
                    modifier = Modifier
                        .clip(RoundedCornerShape(99.dp))
                        .background(IndigoBg.copy(alpha = 0.85f))
                        .clickable { onEditClick() }
                        .padding(horizontal = 8.dp, vertical = 4.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(3.dp),
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Edit,
                        contentDescription = "Edit cards",
                        tint = WarmWhite,
                        modifier = Modifier.size(12.dp),
                    )
                    Text(
                        text = "Edit",
                        fontFamily = Baloo2FontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 11.sp,
                        color = WarmWhite,
                    )
                }
            }
        }

        // Bottom info overlay
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .align(Alignment.BottomStart)
                .padding(horizontal = 12.dp, vertical = 10.dp),
        ) {
            Text(
                text = deck.name,
                fontFamily = Baloo2FontFamily,
                fontWeight = FontWeight.ExtraBold,
                fontSize = 19.sp,
                lineHeight = 20.sp,
                color = WarmWhite,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
            )
            Spacer(Modifier.height(2.dp))
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text(
                    text = if (deck.cards.isEmpty() && deck.isCustom) {
                        "Tap to add cards"
                    } else {
                        "${deck.cards.size} cards"
                    },
                    fontFamily = NunitoFontFamily,
                    fontWeight = FontWeight.Bold,
                    fontSize = 12.sp,
                    color = SoftPeriwinkle,
                )
                if (bestScore > 0) {
                    Text(
                        text = "Best $bestScore",
                        fontFamily = NunitoFontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 12.sp,
                        color = Marigold,
                    )
                }
            }
        }
    }
}

@Composable
private fun BadgePill(text: String, bg: Color, fg: Color) {
    Box(
        modifier = Modifier
            .clip(RoundedCornerShape(99.dp))
            .background(bg)
            .padding(horizontal = 9.dp, vertical = 4.dp),
    ) {
        Text(
            text = text,
            fontFamily = Baloo2FontFamily,
            fontWeight = FontWeight.Bold,
            fontSize = 11.sp,
            color = fg,
        )
    }
}
