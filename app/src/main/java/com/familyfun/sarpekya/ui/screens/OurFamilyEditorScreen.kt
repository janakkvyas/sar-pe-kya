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
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Add
import androidx.compose.material.icons.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Delete
import androidx.compose.material.icons.rounded.Edit
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.Save
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.data.FamilyStickers
import com.familyfun.sarpekya.model.CustomFamilyCard
import com.familyfun.sarpekya.ui.components.FestiveButton
import com.familyfun.sarpekya.ui.components.PillIconButton
import com.familyfun.sarpekya.ui.components.SparkleBackground
import com.familyfun.sarpekya.ui.theme.Baloo2FontFamily
import com.familyfun.sarpekya.ui.theme.CreamIvory
import com.familyfun.sarpekya.ui.theme.DeepInk
import com.familyfun.sarpekya.ui.theme.IndigoBg
import com.familyfun.sarpekya.ui.theme.IndigoSoft
import com.familyfun.sarpekya.ui.theme.IndigoSurface
import com.familyfun.sarpekya.ui.theme.LeafGreen
import com.familyfun.sarpekya.ui.theme.LeafGreenShadow
import com.familyfun.sarpekya.ui.theme.Marigold
import com.familyfun.sarpekya.ui.theme.MarigoldShadow
import com.familyfun.sarpekya.ui.theme.NunitoFontFamily
import com.familyfun.sarpekya.ui.theme.PeacockBlue
import com.familyfun.sarpekya.ui.theme.RaniMagenta
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import com.familyfun.sarpekya.ui.theme.SunsetOrange
import com.familyfun.sarpekya.ui.theme.WarmWhite

@Composable
fun OurFamilyEditorScreen(
    customCards: List<CustomFamilyCard>,
    onAddCard: (word: String, hint: String, stickerKey: String) -> Unit,
    onUpdateCard: (id: String, word: String, hint: String, stickerKey: String) -> Unit,
    onDeleteCard: (id: String) -> Unit,
    onPlay: () -> Unit,
    onBack: () -> Unit,
) {
    var editingId by remember { mutableStateOf<String?>(null) }
    var wordText by remember { mutableStateOf("") }
    var hintText by remember { mutableStateOf("") }
    var selectedSticker by remember { mutableStateOf("star") }

    val resetForm = {
        editingId = null
        wordText = ""
        hintText = ""
        selectedSticker = "star"
    }

    SparkleBackground {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 24.dp, vertical = 14.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            // Top bar
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                PillIconButton(onClick = onBack) {
                    Icon(Icons.Rounded.ArrowBack, contentDescription = "Back", tint = WarmWhite, modifier = Modifier.size(18.dp))
                    Text("Back", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.Bold, fontSize = 14.sp, color = WarmWhite)
                }

                Text(
                    text = "Our Family Deck",
                    fontFamily = Baloo2FontFamily,
                    fontWeight = FontWeight.ExtraBold,
                    fontSize = 26.sp,
                    color = Marigold,
                )

                FestiveButton(
                    onClick = onPlay,
                    enabled = customCards.isNotEmpty(),
                    containerColor = LeafGreen,
                    lipColor = LeafGreenShadow,
                    contentPadding = PaddingValues(horizontal = 18.dp, vertical = 8.dp),
                ) {
                    Icon(Icons.Rounded.PlayArrow, contentDescription = null, tint = WarmWhite, modifier = Modifier.size(20.dp))
                    Spacer(Modifier.width(4.dp))
                    Text("Play (${customCards.size})", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = WarmWhite)
                }
            }

            // Landscape split: Editor form (left) + Saved cards list (right)
            Row(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(18.dp),
            ) {
                Column(
                    modifier = Modifier
                        .weight(0.46f)
                        .fillMaxHeight()
                        .clip(RoundedCornerShape(22.dp))
                        .background(IndigoSurface)
                        .border(1.5.dp, IndigoSoft, RoundedCornerShape(22.dp))
                        .padding(14.dp),
                    verticalArrangement = Arrangement.spacedBy(10.dp),
                ) {
                    Text(
                        text = if (editingId == null) "Add a family card" else "Edit card",
                        fontFamily = Baloo2FontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 18.sp,
                        color = WarmWhite,
                    )

                    OutlinedTextField(
                        value = wordText,
                        onValueChange = { if (it.length <= 40) wordText = it },
                        placeholder = { Text("e.g. Dadi, Chintu, Goa trip", color = SoftPeriwinkle.copy(alpha = 0.7f)) },
                        label = { Text("Word", fontFamily = NunitoFontFamily) },
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth(),
                        colors = OutlinedTextFieldDefaults.colors(
                            focusedBorderColor = Marigold,
                            unfocusedBorderColor = IndigoSoft,
                            focusedTextColor = WarmWhite,
                            unfocusedTextColor = WarmWhite,
                            focusedLabelColor = Marigold,
                            unfocusedLabelColor = SoftPeriwinkle,
                            cursorColor = Marigold,
                        ),
                    )

                    OutlinedTextField(
                        value = hintText,
                        onValueChange = { if (it.length <= 48) hintText = it },
                        placeholder = { Text("Optional funny clue", color = SoftPeriwinkle.copy(alpha = 0.7f)) },
                        label = { Text("Hint (optional)", fontFamily = NunitoFontFamily) },
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth(),
                        colors = OutlinedTextFieldDefaults.colors(
                            focusedBorderColor = PeacockBlue,
                            unfocusedBorderColor = IndigoSoft,
                            focusedTextColor = WarmWhite,
                            unfocusedTextColor = WarmWhite,
                            focusedLabelColor = PeacockBlue,
                            unfocusedLabelColor = SoftPeriwinkle,
                            cursorColor = PeacockBlue,
                        ),
                    )

                    // 6 festive sticker choices
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(6.dp),
                    ) {
                        FamilyStickers.all.forEach { option ->
                            val selected = option.key == selectedSticker
                            Box(
                                modifier = Modifier
                                    .weight(1f)
                                    .height(46.dp)
                                    .clip(RoundedCornerShape(12.dp))
                                    .background(CreamIvory)
                                    .border(
                                        width = if (selected) 3.dp else 1.dp,
                                        color = if (selected) Marigold else IndigoSoft,
                                        shape = RoundedCornerShape(12.dp),
                                    )
                                    .clickable { selectedSticker = option.key }
                                    .padding(4.dp),
                                contentAlignment = Alignment.Center,
                            ) {
                                Image(
                                    painter = painterResource(option.drawableRes),
                                    contentDescription = option.label,
                                    contentScale = ContentScale.Fit,
                                    modifier = Modifier.fillMaxSize(),
                                )
                            }
                        }
                    }

                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp), modifier = Modifier.fillMaxWidth()) {
                        if (editingId != null) {
                            PillIconButton(onClick = resetForm, containerColor = IndigoBg) {
                                Text("Cancel", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.Bold, fontSize = 14.sp, color = SoftPeriwinkle)
                            }
                        }
                        FestiveButton(
                            onClick = {
                                val id = editingId
                                if (id == null) {
                                    onAddCard(wordText, hintText, selectedSticker)
                                } else {
                                    onUpdateCard(id, wordText, hintText, selectedSticker)
                                }
                                resetForm()
                            },
                            enabled = wordText.trim().isNotEmpty(),
                            containerColor = Marigold,
                            lipColor = MarigoldShadow,
                            modifier = Modifier.weight(1f),
                            contentPadding = PaddingValues(vertical = 10.dp),
                        ) {
                            Icon(
                                imageVector = if (editingId == null) Icons.Rounded.Add else Icons.Rounded.Save,
                                contentDescription = null,
                                tint = DeepInk,
                                modifier = Modifier.size(20.dp),
                            )
                            Spacer(Modifier.width(6.dp))
                            Text(
                                text = if (editingId == null) "Add card" else "Save changes",
                                fontFamily = Baloo2FontFamily,
                                fontWeight = FontWeight.ExtraBold,
                                fontSize = 16.sp,
                                color = DeepInk,
                            )
                        }
                    }
                }

                // Right: Saved cards list
                Column(
                    modifier = Modifier
                        .weight(0.54f)
                        .fillMaxHeight()
                        .clip(RoundedCornerShape(22.dp))
                        .background(IndigoSurface.copy(alpha = 0.9f))
                        .border(1.5.dp, IndigoSoft, RoundedCornerShape(22.dp))
                        .padding(14.dp),
                ) {
                    Text(
                        text = "Saved on this phone (${customCards.size})",
                        fontFamily = Baloo2FontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 16.sp,
                        color = SoftPeriwinkle,
                    )
                    Spacer(Modifier.height(8.dp))
                    if (customCards.isEmpty()) {
                        Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                            Text(
                                text = "Add names, nicknames, pets,\nfavorite places & inside jokes!",
                                fontFamily = NunitoFontFamily,
                                fontWeight = FontWeight.SemiBold,
                                fontSize = 15.sp,
                                color = SoftPeriwinkle.copy(alpha = 0.85f),
                            )
                        }
                    } else {
                        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            items(customCards, key = { it.id }) { card ->
                                Row(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .clip(RoundedCornerShape(14.dp))
                                        .background(IndigoBg)
                                        .border(
                                            width = 1.dp,
                                            color = if (editingId == card.id) RaniMagenta else IndigoSoft,
                                            shape = RoundedCornerShape(14.dp),
                                        )
                                        .padding(horizontal = 10.dp, vertical = 7.dp),
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.spacedBy(10.dp),
                                ) {
                                    Image(
                                        painter = painterResource(FamilyStickers.drawableFor(card.stickerKey)),
                                        contentDescription = null,
                                        modifier = Modifier
                                            .size(40.dp)
                                            .clip(RoundedCornerShape(10.dp))
                                            .background(CreamIvory),
                                        contentScale = ContentScale.Fit,
                                    )
                                    Column(modifier = Modifier.weight(1f)) {
                                        Text(
                                            text = card.word,
                                            fontFamily = Baloo2FontFamily,
                                            fontWeight = FontWeight.Bold,
                                            fontSize = 16.sp,
                                            color = WarmWhite,
                                        )
                                        if (card.hint.isNotBlank()) {
                                            Text(
                                                text = card.hint,
                                                fontFamily = NunitoFontFamily,
                                                fontWeight = FontWeight.Medium,
                                                fontSize = 12.sp,
                                                color = SoftPeriwinkle,
                                            )
                                        }
                                    }
                                    IconButton(
                                        onClick = {
                                            editingId = card.id
                                            wordText = card.word
                                            hintText = card.hint
                                            selectedSticker = card.stickerKey
                                        },
                                    ) {
                                        Icon(Icons.Rounded.Edit, contentDescription = "Edit", tint = PeacockBlue, modifier = Modifier.size(20.dp))
                                    }
                                    IconButton(
                                        onClick = {
                                            if (editingId == card.id) resetForm()
                                            onDeleteCard(card.id)
                                        },
                                    ) {
                                        Icon(Icons.Rounded.Delete, contentDescription = "Delete", tint = SunsetOrange, modifier = Modifier.size(20.dp))
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
