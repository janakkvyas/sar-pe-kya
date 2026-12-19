package com.familyfun.sarpekya.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.EmojiEvents
import androidx.compose.material.icons.rounded.Home
import androidx.compose.material.icons.rounded.Replay
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.R
import com.familyfun.sarpekya.model.ResultsState
import com.familyfun.sarpekya.ui.components.AnimatedMascot
import com.familyfun.sarpekya.ui.components.ConfettiOverlay
import com.familyfun.sarpekya.ui.components.FestiveButton
import com.familyfun.sarpekya.ui.components.SparkleBackground
import com.familyfun.sarpekya.ui.theme.Baloo2FontFamily
import com.familyfun.sarpekya.ui.theme.DeepInk
import com.familyfun.sarpekya.ui.theme.IndigoSoft
import com.familyfun.sarpekya.ui.theme.IndigoSurface
import com.familyfun.sarpekya.ui.theme.LeafGreen
import com.familyfun.sarpekya.ui.theme.Marigold
import com.familyfun.sarpekya.ui.theme.MarigoldShadow
import com.familyfun.sarpekya.ui.theme.NunitoFontFamily
import com.familyfun.sarpekya.ui.theme.RaniMagenta
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import com.familyfun.sarpekya.ui.theme.WarmWhite

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun ResultsScreen(
    state: ResultsState,
    onPlayAgain: () -> Unit,
    onAllDecks: () -> Unit,
) {
    val mascotRes = if (state.shouldCelebrate) R.drawable.mascot_celebrate else R.drawable.mascot_encourage
    val headline = when {
        state.isNewBest -> "New Best! Champion!"
        state.score >= 8 -> "Superstar Round!"
        state.score >= 4 -> "Awesome Playing!"
        state.score >= 1 -> "Nice Round!"
        else -> "Fun Warm-Up!"
    }

    SparkleBackground {
        Box(modifier = Modifier.fillMaxSize()) {
            Row(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(horizontal = 24.dp, vertical = 16.dp),
                horizontalArrangement = Arrangement.spacedBy(24.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                // Left column: Golu pose, score, best score
                Column(
                    modifier = Modifier
                        .width(230.dp)
                        .fillMaxHeight(),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center,
                ) {
                    AnimatedMascot(
                        drawableRes = mascotRes,
                        contentDescription = if (state.shouldCelebrate) "Golu celebrating" else "Golu cheering you on",
                        modifier = Modifier.size(164.dp),
                        bobAmplitudeDp = if (state.shouldCelebrate) 7f else 4f,
                        bobDurationMs = if (state.shouldCelebrate) 1200 else 2200,
                    )
                    Spacer(Modifier.height(4.dp))
                    Text(
                        text = "${state.score}",
                        fontFamily = Baloo2FontFamily,
                        fontWeight = FontWeight.ExtraBold,
                        fontSize = 60.sp,
                        lineHeight = 56.sp,
                        color = Marigold,
                    )
                    Text(
                        text = if (state.score == 1) "card guessed" else "cards guessed",
                        fontFamily = NunitoFontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 14.sp,
                        color = SoftPeriwinkle,
                    )
                    Spacer(Modifier.height(8.dp))
                    Row(
                        modifier = Modifier
                            .clip(RoundedCornerShape(99.dp))
                            .background(if (state.isNewBest) RaniMagenta else IndigoSurface)
                            .border(1.5.dp, if (state.isNewBest) Marigold else IndigoSoft, RoundedCornerShape(99.dp))
                            .padding(horizontal = 14.dp, vertical = 5.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(6.dp),
                    ) {
                        Icon(Icons.Rounded.EmojiEvents, contentDescription = null, tint = Marigold, modifier = Modifier.size(16.dp))
                        Text(
                            text = if (state.isNewBest) "New Best: ${state.bestScore}" else "Best: ${state.bestScore}",
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.Bold,
                            fontSize = 13.sp,
                            color = WarmWhite,
                        )
                    }
                }

                // Right column: headline, card breakdown chips, buttons
                Column(
                    modifier = Modifier
                        .weight(1f)
                        .fillMaxHeight(),
                    verticalArrangement = Arrangement.SpaceBetween,
                ) {
                    Column {
                        Text(
                            text = headline,
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.ExtraBold,
                            fontSize = 34.sp,
                            lineHeight = 36.sp,
                            color = WarmWhite,
                        )
                        if (state.deck != null) {
                            Text(
                                text = state.deck.name,
                                fontFamily = NunitoFontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 15.sp,
                                color = Marigold,
                            )
                        }
                    }

                    // Scrollable chip list of guessed & passed cards
                    Box(
                        modifier = Modifier
                            .weight(1f)
                            .fillMaxWidth()
                            .padding(vertical = 10.dp)
                            .clip(RoundedCornerShape(20.dp))
                            .background(IndigoSurface.copy(alpha = 0.85f))
                            .border(1.5.dp, IndigoSoft, RoundedCornerShape(20.dp))
                            .padding(14.dp),
                    ) {
                        if (state.results.isEmpty()) {
                            Text(
                                text = "No cards played yet — try another round!",
                                fontFamily = NunitoFontFamily,
                                fontWeight = FontWeight.SemiBold,
                                fontSize = 15.sp,
                                color = SoftPeriwinkle,
                                modifier = Modifier.align(Alignment.Center),
                            )
                        } else {
                            FlowRow(
                                modifier = Modifier
                                    .fillMaxSize()
                                    .verticalScroll(rememberScrollState()),
                                horizontalArrangement = Arrangement.spacedBy(8.dp),
                                verticalArrangement = Arrangement.spacedBy(8.dp),
                            ) {
                                state.results.forEach { item ->
                                    val bg = if (item.guessed) LeafGreen else IndigoSoft.copy(alpha = 0.7f)
                                    val fg = if (item.guessed) WarmWhite else SoftPeriwinkle
                                    Row(
                                        modifier = Modifier
                                            .clip(RoundedCornerShape(99.dp))
                                            .background(bg)
                                            .padding(horizontal = 12.dp, vertical = 6.dp),
                                        verticalAlignment = Alignment.CenterVertically,
                                        horizontalArrangement = Arrangement.spacedBy(5.dp),
                                    ) {
                                        Icon(
                                            imageVector = if (item.guessed) Icons.Rounded.Check else Icons.Rounded.Close,
                                            contentDescription = null,
                                            tint = fg,
                                            modifier = Modifier.size(15.dp),
                                        )
                                        Text(
                                            text = item.card.word,
                                            fontFamily = NunitoFontFamily,
                                            fontWeight = FontWeight.Bold,
                                            fontSize = 14.sp,
                                            color = fg,
                                            textDecoration = if (item.guessed) TextDecoration.None else TextDecoration.LineThrough,
                                        )
                                    }
                                }
                            }
                        }
                    }

                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(14.dp),
                    ) {
                        FestiveButton(
                            onClick = onAllDecks,
                            containerColor = WarmWhite,
                            lipColor = SoftPeriwinkle,
                            modifier = Modifier.weight(1f),
                            contentPadding = PaddingValues(horizontal = 20.dp, vertical = 12.dp),
                        ) {
                            Icon(Icons.Rounded.Home, contentDescription = null, tint = DeepInk, modifier = Modifier.size(22.dp))
                            Spacer(Modifier.width(8.dp))
                            Text("All decks", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.ExtraBold, fontSize = 19.sp, color = DeepInk)
                        }
                        FestiveButton(
                            onClick = onPlayAgain,
                            containerColor = Marigold,
                            lipColor = MarigoldShadow,
                            modifier = Modifier.weight(1f),
                            contentPadding = PaddingValues(horizontal = 20.dp, vertical = 12.dp),
                        ) {
                            Icon(Icons.Rounded.Replay, contentDescription = null, tint = DeepInk, modifier = Modifier.size(22.dp))
                            Spacer(Modifier.width(8.dp))
                            Text("Play again", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.ExtraBold, fontSize = 19.sp, color = DeepInk)
                        }
                    }
                }
            }

            // 60 fps confetti celebration overlay
            ConfettiOverlay(active = state.shouldCelebrate)
        }
    }
}
