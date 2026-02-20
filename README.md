# AI-Gallery-Cleaner
AI-powered duplicate photo detection and cleanup tool using CNN embeddings and computer vision.

## Features

- 🧠 **CNN-based similarity detection** using MobileNetV2 embeddings
- 🎯 **Smart quality scoring** based on sharpness, brightness, and face detection
- 🔧 **Flexible threshold modes** - Auto or Manual similarity adjustment
- 👁️ **Visual preview** with thumbnail grid for easy review
- ♻️ **Undo support** - restore moved files with one click
- ✨ **Modern animated UI** with smooth transitions and hover effects
- 🎨 **Card-based design** with glassmorphism and gradient accents
- 🎭 **Interactive elements** with real-time visual feedback
- 🌓 **Dark/Light mode switching** - toggle themes instantly with one click

## Project Structure

```
ai-gallery-cleaner/
├── app/
│   ├── __init__.py
│   ├── service.py             # Main entry point
│   ├── core/
│   │   ├── __init__.py
│   │   ├── models.py          # ML models and embeddings
│   │   ├── quality.py         # Quality scoring utilities
│   │   ├── grouping.py        # Duplicate grouping logic
│   │   └── file_ops.py        # File operations (move, restore)
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── app.py             # Main UI application
│   │   ├── components.py      # UI components
│   │   ├── animations.py
│   │   └── styles.py          # UI styling constants
│   └── config/
│       ├── __init__.py
│       └── settings.py        # Configuration and constants
├── pyproject.toml
├── .gitignore
├── bootstrap.bat
├── lint.sh
├── QUICKSTART_UI.md
├── SETUP.md
├── README.md
└── run.bat
```

### Setup
**Refer `SETUP.md` file.**

### Workflow

1. **Select Folder** - Choose the directory containing your images
2. **Set Threshold** - Use Auto mode or adjust Manual slider (Strict ← → Loose)
3. **Start Scanning** - AI analyzes images and groups similar ones
4. **Review Results** - Preview groups with thumbnails, best photos highlighted in green
5. **Adjust Selection** - Uncheck photos you want to keep
6. **Start Cleaning** - Move duplicates to "Duplicates" folder
7. **Undo** (if needed) - Restore all moved files

## How It Works

### 1. Embedding Extraction
Uses **MobileNetV2** (pre-trained on ImageNet) to extract 1280-dimensional feature vectors from each image.

### 2. Quality Scoring
Combines three metrics:
- **Sharpness** (60%) - Laplacian variance
- **Brightness** (20%) - Mean pixel intensity
- **Face Score** (20%) - Bonus for detected faces

### 3. Grouping Algorithm
- Computes cosine distance matrix between all embeddings
- Groups images below similarity threshold
- Keeps best quality photo from each group

### 4. Safe Cleanup
- Moves duplicates to "Duplicates" subfolder
- Creates restore log for undo functionality
- Non-destructive operation

## Technical Stack

- **TensorFlow/Keras** - Deep learning framework
- **OpenCV** - Computer vision operations
- **scikit-learn** - Cosine distance calculations
- **PIL/Pillow** - Image processing
- **Tkinter** - GUI framework

## License

MIT License - Feel free to use and modify!

## Contributing

Contributions welcome! Please open an issue or submit a PR.

## Troubleshooting

**Q: Application is slow on first run**  
A: MobileNetV2 model downloads on first use (~14MB). Subsequent runs are faster.

**Q: Some images not detected**  
A: Ensure images are valid formats (JPG, PNG). Check file permissions.

**Q: UI not responsive during scanning**  
A: This is normal - processing runs in background thread. Cancel button available.

## UI Features ✨

The application now includes a **modern animated UI** with:

### Visual Design
- 🎨 **Card-based Layout** - Modern cards with subtle shadows and borders
- 🌈 **Gradient Accents** - Purple-blue gradient color scheme
- 🌓 **Dark/Light Mode** - Seamless theme switching with one click
- 💎 **Glassmorphism** - Translucent effects for modern aesthetics

### Theme Switching 🌓
- **Toggle Button**: Top-right corner (🌙/☀️ icon)
- **Dark Mode**: Deep blacks with vibrant accents, perfect for low-light
- **Light Mode**: Clean whites with clear contrast, ideal for bright environments
- **Instant Updates**: All UI components update in real-time
- **Smart Colors**: Optimized contrast and readability for both themes

### Animations
- ✨ **Fade-in Effects** - Smooth element appearances
- 🎭 **Hover Animations** - Interactive button and card effects
- 📊 **Progress Transitions** - Animated progress bars with easing
- 🔄 **Loading Spinner** - Modern circular loading indicator

### Interactive Elements
- 🎮 **Button Effects** - Lift on hover, press on click
- 🖱️ **Hand Cursors** - Clear indication of clickable elements
- 💫 **Dynamic Icons** - Status icons that change based on app state
- 🎯 **Visual Feedback** - Real-time response to all user actions

See [THEME_SWITCHING.md](THEME_SWITCHING.md) for complete theme documentation and [UI_IMPROVEMENTS.md](UI_IMPROVEMENTS.md) for UI enhancement details.

## Credits

Built with ❤️ using modern Python, AI/ML, and UI/UX best practices.