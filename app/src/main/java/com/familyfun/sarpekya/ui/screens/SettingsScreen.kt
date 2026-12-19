package com.familyfun.sarpekya.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.ArrowBack
import androidx.compose.material.icons.rounded.GraphicEq
import androidx.compose.material.icons.rounded.MusicNote
import androidx.compose.material.icons.rounded.Vibration
import androidx.compose.material3.Icon
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.model.AppSettings
import com.familyfun.sarpekya.model.ControlsMode
import com.familyfun.sarpekya.model.TiltSensitivity
import com.familyfun.sarpekya.ui.components.LiveTiltBar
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
import com.familyfun.sarpekya.ui.theme.PeacockBlue
import com.familyfun.sarpekya.ui.theme.RaniMagenta
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import com.familyfun.sarpekya.ui.theme.WarmWhite

@Composable
fun SettingsScreen(
    settings: AppSettings,
    liveTiltDegrees: Float,
    onSelectTiltSensitivity: (TiltSensitivity) -> Unit,
    onSelectControlsMode: (ControlsMode) -> Unit,
    onToggleMusic: (Boolean) -> Unit,
    onToggleSfx: (Boolean) -> Unit,
    onToggleVibration: (Boolean) -> Unit,
    onBack: () -> Unit,
) {
    SparkleBackground {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 24.dp, vertical = 14.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                PillIconButton(onClick = onBack) {
                    Icon(Icons.Rounded.ArrowBack, contentDescription = "Back", tint = WarmWhite, modifier = Modifier.size(18.dp))
                    Text("Decks", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.Bold, fontSize = 14.sp, color = WarmWhite)
                }

                Text(
                    text = "Settings",
                    fontFamily = Baloo2FontFamily,
                    fontWeight = FontWeight.ExtraBold,
                    fontSize = 28.sp,
                    color = Marigold,
                )

                Text(
                    text = "100% offline · No ads",
                    fontFamily = NunitoFontFamily,
                    fontWeight = FontWeight.Bold,
                    fontSize = 12.sp,
                    color = SoftPeriwinkle,
                )
            }

            Row(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(18.dp),
            ) {
                // Left: Tilt needed + live tilt bar + Controls mode
                Column(
                    modifier = Modifier
                        .weight(0.58f)
                        .fillMaxHeight()
                        .clip(RoundedCornerShape(22.dp))
                        .background(IndigoSurface)
                        .border(1.5.dp, IndigoSoft, RoundedCornerShape(22.dp))
                        .padding(16.dp),
                    verticalArrangement = Arrangement.SpaceBetween,
                ) {
                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Text(
                            text = "Tilt needed",
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.Bold,
                            fontSize = 18.sp,
                            color = WarmWhite,
                        )
                        Row(
                            modifier = Modifier.fillMaxWidth(),
                            horizontalArrangement = Arrangement.spacedBy(10.dp),
                        ) {
                            TiltSensitivity.entries.forEach { preset ->
                                val selected = preset == settings.tiltSensitivity
                                Column(
                                    modifier = Modifier
                                        .weight(1f)
                                        .clip(RoundedCornerShape(14.dp))
                                        .background(if (selected) Marigold else IndigoBg)
                                        .border(
                                            width = 2.dp,
                                            color = if (selected) WarmWhite else IndigoSoft,
                                            shape = RoundedCornerShape(14.dp),
                                        )
                                        .clickable { onSelectTiltSensitivity(preset) }
                                        .padding(horizontal = 10.dp, vertical = 8.dp),
                                    horizontalAlignment = Alignment.CenterHorizontally,
                                ) {
                                    Text(
                                        text = preset.label,
                                        fontFamily = Baloo2FontFamily,
                                        fontWeight = FontWeight.ExtraBold,
                                        fontSize = 16.sp,
                                        color = if (selected) DeepInk else WarmWhite,
                                    )
                                    Text(
                                        text = "${preset.triggerAngleDeg.toInt()}° · ${preset.holdDurationMs}ms",
                                        fontFamily = NunitoFontFamily,
                                        fontWeight = FontWeight.Bold,
                                        fontSize = 11.sp,
                                        color = if (selected) DeepInk.copy(alpha = 0.85f) else SoftPeriwinkle,
                                    )
                                }
                            }
                        }
                        Spacer(Modifier.height(2.dp))
                        LiveTiltBar(
                            tiltDegrees = liveTiltDegrees,
                            triggerAngleDeg = settings.tiltSensitivity.triggerAngleDeg,
                        )
                    }

                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Text(
                            text = "Controls",
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.Bold,
                            fontSize = 18.sp,
                            color = WarmWhite,
                        )
                        Row(
                            modifier = Modifier.fillMaxWidth(),
                            horizontalArrangement = Arrangement.spacedBy(10.dp),
                        ) {
                            ControlsMode.entries.forEach { mode ->
                                val selected = mode == settings.controlsMode
                                Column(
                                    modifier = Modifier
                                        .weight(1f)
                                        .clip(RoundedCornerShape(14.dp))
                                        .background(if (selected) PeacockBlue else IndigoBg)
                                        .border(
                                            width = 2.dp,
                                            color = if (selected) WarmWhite else IndigoSoft,
                                            shape = RoundedCornerShape(14.dp),
                                        )
                                        .clickable { onSelectControlsMode(mode) }
                                        .padding(horizontal = 8.dp, vertical = 8.dp),
                                    horizontalAlignment = Alignment.CenterHorizontally,
                                ) {
                                    Text(
                                        text = mode.label,
                                        fontFamily = Baloo2FontFamily,
                                        fontWeight = FontWeight.ExtraBold,
                                        fontSize = 16.sp,
                                        color = WarmWhite,
                                    )
                                    Text(
                                        text = mode.description,
                                        fontFamily = NunitoFontFamily,
                                        fontWeight = FontWeight.SemiBold,
                                        fontSize = 10.sp,
                                        color = WarmWhite.copy(alpha = 0.85f),
                                        maxLines = 1,
                                    )
                                }
                            }
                        }
                    }
                }

                // Right: Music, Sound effects & Vibration toggles
                Column(
                    modifier = Modifier
                        .weight(0.42f)
                        .fillMaxHeight()
                        .clip(RoundedCornerShape(22.dp))
                        .background(IndigoSurface)
                        .border(1.5.dp, IndigoSoft, RoundedCornerShape(22.dp))
                        .padding(16.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp),
                ) {
                    Text(
                        text = "Sound & Feedback",
                        fontFamily = Baloo2FontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 18.sp,
                        color = WarmWhite,
                    )

                    SettingToggleRow(
                        icon = Icons.Rounded.MusicNote,
                        tint = Marigold,
                        title = "Music",
                        subtitle = "Menu & round loops",
                        checked = settings.musicEnabled,
                        onCheckedChange = onToggleMusic,
                    )
                    SettingToggleRow(
                        icon = Icons.Rounded.GraphicEq,
                        tint = PeacockBlue,
                        title = "Sound effects",
                        subtitle = "Correct, pass & timer",
                        checked = settings.sfxEnabled,
                        onCheckedChange = onToggleSfx,
                    )
                    SettingToggleRow(
                        icon = Icons.Rounded.Vibration,
                        tint = RaniMagenta,
                        title = "Vibration",
                        subtitle = "Gentle buzz on cards",
                        checked = settings.vibrationEnabled,
                        onCheckedChange = onToggleVibration,
                    )
                }
            }
        }
    }
}

@Composable
private fun SettingToggleRow(
    icon: ImageVector,
    tint: androidx.compose.ui.graphics.Color,
    title: String,
    subtitle: String,
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(16.dp))
            .background(IndigoBg)
            .border(1.dp, IndigoSoft, RoundedCornerShape(16.dp))
            .clickable { onCheckedChange(!checked) }
            .padding(horizontal = 14.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Icon(icon, contentDescription = null, tint = tint, modifier = Modifier.size(26.dp))
        Column(modifier = Modifier.weight(1f)) {
            Text(
                text = title,
                fontFamily = Baloo2FontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 16.sp,
                color = WarmWhite,
            )
            Text(
                text = subtitle,
                fontFamily = NunitoFontFamily,
                fontWeight = FontWeight.Medium,
                fontSize = 12.sp,
                color = SoftPeriwinkle,
            )
        }
        Switch(
            checked = checked,
            onCheckedChange = onCheckedChange,
            colors = SwitchDefaults.colors(
                checkedThumbColor = WarmWhite,
                checkedTrackColor = LeafGreen,
                uncheckedThumbColor = SoftPeriwinkle,
                uncheckedTrackColor = IndigoSoft,
            ),
        )
    }
}
