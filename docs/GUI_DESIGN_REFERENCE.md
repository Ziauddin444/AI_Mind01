# MIND GUI - Visual Design Reference

## Color Palette

### Primary Colors
```
🟢 Cyan (Accent)        #00d4ff
🔵 Dark Blue (Primary)  #0099ff
⚫ Background           #0a0e27
⚪ Light Background     #0f1329
```

### Status Colors
```
🟢 Ready (Online)       #00ff00
🟠 Listening            #ffaa00
🔵 Thinking             #0099ff
🔴 Offline              #ff0000
🟡 Warning              #ffff00
```

### Text Colors
```
✍️  MIND Response        #00ff00 (Green)
👤 User Message         #0099ff (Blue)
⚙️  System Message       #ffff00 (Yellow)
```

---

## GUI Layout

### Full Screen Layout

```
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║                      M I N D                                   ║  Header (40px)
║     Modular Intelligent Natural Dialogue Assistant           ║
║                                                                ║
╠════════════════════════════════════════════════════════════════╣
║                                                                ║
║                                                                ║
║                                                                ║
║                      ┌────────────────┐                       ║  Status Section
║                      │     MIND       │                       ║  (200px)
║                      │    ONLINE      │                       ║
║                      └────────────────┘                       ║
║                          ● Ready                              ║
║                                                                ║
║                                                                ║
╠════════════════════════════════════════════════════════════════╣
║                                                                ║
║  ┌──────────────────────────────────────────────────────────┐ ║
║  │ [14:23:45] System: MIND initialized                     │ ║
║  │ [14:23:46] You: What time is it?                        │ ║
║  │ [14:23:47] MIND: 2:45 PM                                │ ║
║  │ [14:23:50] You: Tell me a joke                          │ ║
║  │ [14:23:52] MIND: Why did the AI go to school?          │ ║
║  │            To improve its neural network!               │ ║
║  │                                                          │ ║
║  │                                                          │ ║
║  │                                                          │ ║
║  └──────────────────────────────────────────────────────────┘ ║  Chat Display
║                                                                ║  (400px)
║                                                                ║
╠════════════════════════════════════════════════════════════════╣
║                                                                ║
║  [ Clear Chat ]              [ Exit MIND ]                    ║  Controls (50px)
║                                                                ║
╚════════════════════════════════════════════════════════════════╝

Total: 1000 x 700 pixels (resizable)
```

---

## Status Indicator Detailed View

### Circular Indicator

```
        ╔═══════════════╗
        ║               ║
        ║   M I N D     ║
        ║   O N L I N E ║
        ║               ║
        ╚═══════════════╝

Border: Cyan (#00d4ff)
Background: Dark Blue (#001a33)
Text: Cyan (#00d4ff)
Radius: 100px (perfectly round)
Size: 200x200px
```

### Status Text Below

```
State               Color       Display
─────────────────────────────────────────
Ready               Green       ● Ready
Listening           Orange      ● Listening...
Thinking            Blue        ● Thinking...
Offline             Red         ● Offline
```

---

## Chat Message Examples

### User Message
```
[14:23:47] You: What time is it?
           ↑                      ↑
       Timestamp             Message (Blue text)
```

### MIND Response
```
[14:23:48] MIND: 2:45 PM
           ↑              ↑
       Timestamp    Message (Green text)
```

### System Message
```
[14:23:45] System: MIND initialized
           ↑                          ↑
       Timestamp               Message (Yellow text)
```

---

## Font Specifications

### Header Title
```
Font:       Orbitron
Size:       32px
Weight:     Bold
Color:      Cyan (#00d4ff)
Text:       M I N D
Spacing:    Wide (letters separated)
```

### Header Subtitle
```
Font:       Orbitron
Size:       12px
Weight:     Regular
Color:      Blue (#0099ff)
Text:       Modular Intelligent Natural Dialogue Assistant
```

### Chat Display
```
Font:       Consolas (Monospace)
Size:       11px
Weight:     Regular
Color:      Depends on sender
Example:    [14:23:47] You: Hello MIND
```

### Status Label
```
Font:       Orbitron
Size:       12px
Weight:     Regular
Color:      Dynamic (Green/Orange/Blue/Red)
```

### Buttons
```
Font:       Orbitron
Size:       11px
Weight:     Regular
Color:      Cyan (#00d4ff)
```

---

## Animation States

### Status Indicator

```
Ready State:
┌─────────────────┐
│                 │
│   MIND ONLINE   │ ← Cyan border glowing
│                 │
└─────────────────┘
    ● Ready        ← Green dot

Listening State:
┌─────────────────┐
│                 │
│   MIND ONLINE   │ ← Orange border (listening)
│                 │
└─────────────────┘
    ● Listening... ← Orange text

Thinking State:
┌─────────────────┐
│                 │
│   MIND ONLINE   │ ← Blue border (processing)
│                 │
└─────────────────┘
    ● Thinking...  ← Blue text
```

---

## Responsive Design

### Scaling (Window Resizable)

```
Minimum Size:  800x600
Default Size:  1000x700
Maximum Size:  Unlimited

Elements Scale:
- Header:      Always at top (proportional height)
- Status:      Centered (scales with window)
- Chat:        Expands/contracts with window
- Buttons:     Always at bottom (fixed height)
```

---

## Dark Theme Colors Used

### Background Colors
```
Primary Background:    #0a0e27 (Very dark blue-black)
Secondary Background:  #0f1329 (Slightly lighter)
Chat Background:       #0a0e27 (Dark)
Border Color:          #00d4ff (Cyan)
Hover Color (Button):  #003366 (Darker blue)
```

### Text Colors
```
Primary Text:          #ffffff (White, fallback)
MIND Response:         #00ff00 (Bright green)
User Message:          #0099ff (Bright blue)
System Message:        #ffff00 (Yellow)
Title:                 #00d4ff (Cyan)
Subtitle:              #0099ff (Blue)
Error:                 #ff6666 (Light red)
```

---

## Button Styling

### Clear Chat Button
```
Text:           "Clear Chat"
Background:     #003366 (Dark blue)
Hover:          #0066cc (Brighter blue)
Text Color:     #00d4ff (Cyan)
Border Radius:  8px
```

### Exit Button
```
Text:           "Exit MIND"
Background:     #330000 (Dark red)
Hover:          #cc0000 (Brighter red)
Text Color:     #ff6666 (Light red)
Border Radius:  8px
```

---

## Spacing & Padding

### Outer Spacing
```
Window Padding:   20px all sides
Header Padding:   15px vertical, 20px horizontal
Status Padding:   40px top, 20px bottom
Chat Padding:     10px all sides
Control Padding:  20px horizontal, 5px vertical
```

### Inner Spacing
```
Title to Subtitle:     0px (tight)
Subtitle to Status:    20px
Status Circle to Text: 20px
Messages in Chat:      2px line spacing
```

---

## Shadow & Effects

### Border Effects
```
Status Circle Border:  3px solid cyan
Chat Box Border:       2px solid cyan
Button Border:         None (flat design)
```

### No Shadows (Flat Design)
```
- No drop shadows
- No glow effects
- Clean, minimal aesthetic
- Sharp edges on most elements
- Rounded corners on buttons (8px)
```

---

## Typography Hierarchy

```
Level 1 (Largest):    MIND (32px, Orbitron, Bold)
Level 2:              Subtitle (12px, Orbitron)
Level 3:              Status Text (12px, Orbitron)
Level 4 (Chat):       Messages (11px, Consolas)
Level 5 (Smallest):   Timestamps (11px, Consolas)
```

---

## Accessibility

### Color Contrast
```
Cyan on Dark:     ✓ High contrast
Green on Dark:    ✓ High contrast
Blue on Dark:     ✓ High contrast
Yellow on Dark:   ✓ High contrast
```

### Font Readability
```
Monospace Chat:   ✓ Easy to read
Orbitron Title:   ✓ Distinctive
11px Size:        ✓ Readable
```

---

## Customization Guide

To change colors, edit these sections in `gui.py`:

```python
# Header colors
text_color="#00d4ff"  # Cyan → Change here

# Status indicator
fg_color="#001a33"    # Dark blue circle → Change here
border_color="#00d4ff" # Cyan border → Change here

# Chat display
text_color="#00ff00"   # Green MIND text → Change here
fg_color="#0a0e27"     # Background → Change here

# Buttons
fg_color="#003366"     # Button background → Change here
hover_color="#0066cc"  # Button hover → Change here
text_color="#00d4ff"   # Button text → Change here
```

---

## Browser-like Console

The chat display mimics a retro-futuristic command console:

```
┌─────────────────────────────────────┐
│ $ MIND > Ready                      │
│                                     │
│ > What is AI?                       │
│ $ Artificial Intelligence is...    │
│                                     │
│ > Tell me the time                  │
│ $ 14:23:47                          │
│                                     │
└─────────────────────────────────────┘
```

This creates a sci-fi terminal vibe! 🚀
