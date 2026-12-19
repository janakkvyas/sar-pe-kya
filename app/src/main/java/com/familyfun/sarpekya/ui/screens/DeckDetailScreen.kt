package com.familyfun.sarpekya.ui.screens

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.ArrowBack
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Edit
import androidx.compose.material.icons.rounded.EmojiEvents
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.SkipNext
import androidx.compose.material.icons.rounded.Smartphone
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.model.ControlsMode
import com.familyfun.sarpekya.model.DeckInfo
import com.familyfun.sarpekya.model.RoundLength
import com.familyfun.sarpekya.ui.components.FestiveButton
import com.familyfun.sarpekya.ui.components.PillIconButton
import com.familyfun.sarpekya.ui.components.SparkleBackground
import com.familyfun.sarpekya.ui.theme.Baloo2FontFamily
import com.familyfun.sarpekya.ui.theme.DeepInk
import com.familyfun.sarpekya.ui.theme.IndigoBg
import com.familyfun.sarpekya.ui.theme.IndigoSoft
import com.familyfun.sarpekya.ui.theme.IndigoSurface
import com.familyfun.sarpekya.ui.theme.LeafGreen
import com.familyfun.sarpekya.ui.theme.Marigold
import com.familyfun.sarpekya.ui.theme.MarigoldShadow
import com.familyfun.sarpekya.ui.theme.NunitoFontFamily
import com.familyfun.sarpekya.ui.theme.PeacockBlue
import com.familyfun.sarpekya.ui.theme.PeacockBlueShadow
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import com.familyfun.sarpekya.ui.theme.SunsetOrange
import com.familyfun.sarpekya.ui.theme.WarmWhite

@Composable
fun DeckDetailScreen(
    deck: DeckInfo,
    bestScore: Int,
    selectedRoundLength: RoundLength,
    controlsMode: ControlsMode,
    onSelectRoundLength: (RoundLength) -> Unit,
    onPlay: () -> Unit,
    onEditCards: () -> Unit,
    onBack: () -> Unit,
) {
    SparkleBackground {
        Row(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 24.dp, vertical = 16.dp),
            horizontalArrangement = Arrangement.spacedBy(24.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            // Left: Back button + big deck cover + stats
            Column(
                modifier = Modifier.fillMaxHeight(),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.SpaceBetween,
            ) {
                PillIconButton(
                    onClick = onBack,
                    modifier = Modifier.align(Alignment.Start),
                ) {
                    Icon(Icons.Rounded.ArrowBack, contentDescription = "Back", tint = WarmWhite, modifier = Modifier.size(18.dp))
                    Text("Decks", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.Bold, fontSize = 14.sp, color = WarmWhite)
                }

                Box(
                    modifier = Modifier
                        .weight(1f)
                        .padding(vertical = 10.dp)
                        .aspectRatio(0.75f)
                        .shadow(12.dp, RoundedCornerShape(22.dp))
                        .clip(RoundedCornerShape(22.dp))
                        .border(3.dp, Color(deck.accentHex), RoundedCornerShape(22.dp)),
                ) {
                    Image(
                        painter = painterResource(deck.coverRes),
                        contentDescription = deck.name,
                        contentScale = ContentScale.Crop,
                        modifier = Modifier.fillMaxSize(),
                    )
                }

                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    StatBadge("${deck.cards.size} cards", PeacockBlue)
                    if (bestScore > 0) {
                        StatBadge("Best $bestScore", Marigold, icon = Icons.Rounded.EmojiEvents)
                    }
                }
            }

            // Right: Title, one-line tip, 3 how-to steps, round length, Play button
            Column(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxHeight(),
                verticalArrangement = Arrangement.SpaceBetween,
            ) {
                Column {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(10.dp),
                    ) {
                        Text(
                            text = deck.name,
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.ExtraBold,
                            fontSize = 36.sp,
                            lineHeight = 36.sp,
                            color = WarmWhite,
                        )
                        if (deck.isToddler) {
                            Box(
                                modifier = Modifier
                                    .clip(RoundedCornerShape(99.dp))
                                    .background(LeafGreen)
                                    .padding(horizontal = 10.dp, vertical = 4.dp),
                            ) {
                                Text(
                                    text = "Little ones",
                                    fontFamily = Baloo2FontFamily,
                                    fontWeight = FontWeight.Bold,
                                    fontSize = 12.sp,
                                    color = WarmWhite,
                                )
                            }
                        }
                    }
                    Text(
                        text = deck.tip,
                        fontFamily = NunitoFontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 16.sp,
                        color = Marigold,
                    )
                }

                // Three how-to-play steps (adapts to Tilt / Tap / Both)
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(12.dp),
                ) {
                    StepCard(
                        icon = Icons.Rounded.Smartphone,
                        accent = PeacockBlue,
                        title = "1. Forehead",
                        body = "Hold phone upright, screen facing the family.",
                        modifier = Modifier.weight(1f),
                    )
                    StepCard(
                        icon = Icons.Rounded.CheckCircle,
                        accent = LeafGreen,
                        title = "2. Correct",
                        body = when (controlsMode) {
                            ControlsMode.TAP -> "Tap Got it in the bottom-right corner."
                            ControlsMode.TILT -> "Nod screen toward the floor."
                            ControlsMode.BOTH -> "Nod to the floor or tap bottom-right."
                        },
                        modifier = Modifier.weight(1f),
                    )
                    StepCard(
                        icon = Icons.Rounded.SkipNext,
                        accent = SunsetOrange,
                        title = "3. Pass",
                        body = when (controlsMode) {
                            ControlsMode.TAP -> "Tap Pass in the bottom-left corner."
                            ControlsMode.TILT -> "Tilt screen toward the ceiling."
                            ControlsMode.BOTH -> "Tilt to ceiling or tap bottom-left."
                        },
                        modifier = Modifier.weight(1f),
                    )
                }

                // Round length picker
                Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text(
                        text = "Round length",
                        fontFamily = NunitoFontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 13.sp,
                        color = SoftPeriwinkle,
                    )
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(10.dp),
                    ) {
                        RoundLength.entries.forEach { length ->
                            val selected = length == selectedRoundLength
                            Box(
                                modifier = Modifier
                                    .weight(1f)
                                    .height(50.dp)
                                    .clip(RoundedCornerShape(16.dp))
                                    .background(if (selected) WarmWhite else IndigoSurface)
                                    .border(
                                        width = 2.dp,
                                        color = if (selected) Marigold else IndigoSoft,
                                        shape = RoundedCornerShape(16.dp),
                                    )
                                    .clickable { onSelectRoundLength(length) },
                                contentAlignment = Alignment.Center,
                            ) {
                                Text(
                                    text = length.label,
                                    fontFamily = Baloo2FontFamily,
                                    fontWeight = FontWeight.Bold,
                                    fontSize = if (length.isUntimed) 13.sp else 16.sp,
                                    lineHeight = 14.sp,
                                    color = if (selected) DeepInk else WarmWhite,
                                    textAlign = TextAlign.Center,
                                )
                            }
                        }
                    }
                }

                // Actions row
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(14.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    if (deck.isCustom) {
                        FestiveButton(
                            onClick = onEditCards,
                            containerColor = PeacockBlue,
                            lipColor = PeacockBlueShadow,
                            contentPadding = PaddingValues(horizontal = 22.dp, vertical = 14.dp),
                        ) {
                            Icon(Icons.Rounded.Edit, contentDescription = null, tint = WarmWhite, modifier = Modifier.size(22.dp))
                            Spacer(Modifier.width(8.dp))
                            Text("Edit cards", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.ExtraBold, fontSize = 18.sp, color = WarmWhite)
                        }
                    }

                    FestiveButton(
                        onClick = onPlay,
                        containerColor = Marigold,
                        lipColor = MarigoldShadow,
                        modifier = Modifier.weight(1f),
                        contentPadding = PaddingValues(horizontal = 28.dp, vertical = 14.dp),
                    ) {
                        Icon(Icons.Rounded.PlayArrow, contentDescription = null, tint = DeepInk, modifier = Modifier.size(30.dp))
                        Spacer(Modifier.width(8.dp))
                        Text(
                            text = if (deck.isCustom && deck.cards.isEmpty()) "Add cards to play" else "PLAY",
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.ExtraBold,
                            fontSize = 24.sp,
                            color = DeepInk,
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun StepCard(
    icon: ImageVector,
    accent: Color,
    title: String,
    body: String,
    modifier: Modifier = Modifier,
) {
    Column(
        modifier = modifier
            .clip(RoundedCornerShape(18.dp))
            .background(IndigoSurface)
            .border(1.5.dp, accent.copy(alpha = 0.5f), RoundedCornerShape(18.dp))
            .padding(horizontal = 12.dp, vertical = 11.dp),
        verticalArrangement = Arrangement.spacedBy(4.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            Icon(icon, contentDescription = null, tint = accent, modifier = Modifier.size(20.dp))
            Text(
                text = title,
                fontFamily = Baloo2FontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 15.sp,
                color = WarmWhite,
            )
        }
        Text(
            text = body,
            fontFamily = NunitoFontFamily,
            fontWeight = FontWeight.SemiBold,
            fontSize = 12.sp,
            lineHeight = 15.sp,
            color = SoftPeriwinkle,
        )
    }
}

@Composable
private fun StatBadge(
    text: String,
    color: Color,
    icon: ImageVector? = null,
) {
    Row(
        modifier = Modifier
            .clip(RoundedCornerShape(99.dp))
            .background(IndigoBg.copy(alpha = 0.9f))
            .border(1.5.dp, color.copy(alpha = 0.7f), RoundedCornerShape(99.dp))
            .padding(horizontal = 11.dp, vertical = 5.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(4.dp),
    ) {
        if (icon != null) {
            Icon(icon, contentDescription = null, tint = color, modifier = Modifier.size(14.dp))
        }
        Text(
            text = text,
            fontFamily = Baloo2FontFamily,
            fontWeight = FontWeight.Bold,
            fontSize = 12.sp,
            color = color,
        )
    }
}
