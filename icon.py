"""Icon generator for iOS, iPadOS, macOS, watchOS, and Android platforms."""

import json
import re
from pathlib import Path
from typing import Dict, List, Tuple

from PIL import Image

# --- Constants ---
OUTPUT_DIR = "Output"
SOURCE_IMAGE = "logo.png"
CONTENTS_JSON_VERSION = 1

# --- Icon Definitions ---

# iPhone
IPHONE_ICONS: List[Dict] = [
    {"size": "20x20", "idiom": "iphone", "scale": "2x", "pt": 20},
    {"size": "20x20", "idiom": "iphone", "scale": "3x", "pt": 20},
    {"size": "29x29", "idiom": "iphone", "scale": "2x", "pt": 29},
    {"size": "29x29", "idiom": "iphone", "scale": "3x", "pt": 29},
    {"size": "40x40", "idiom": "iphone", "scale": "2x", "pt": 40},
    {"size": "40x40", "idiom": "iphone", "scale": "3x", "pt": 40},
    {"size": "60x60", "idiom": "iphone", "scale": "2x", "pt": 60},
    {"size": "60x60", "idiom": "iphone", "scale": "3x", "pt": 60},
    {"size": "1024x1024", "idiom": "ios-marketing", "scale": "1x", "pt": 1024},
]

# iPad
IPAD_ICONS: List[Dict] = [
    {"size": "20x20", "idiom": "ipad", "scale": "1x", "pt": 20},
    {"size": "20x20", "idiom": "ipad", "scale": "2x", "pt": 20},
    {"size": "29x29", "idiom": "ipad", "scale": "1x", "pt": 29},
    {"size": "29x29", "idiom": "ipad", "scale": "2x", "pt": 29},
    {"size": "40x40", "idiom": "ipad", "scale": "1x", "pt": 40},
    {"size": "40x40", "idiom": "ipad", "scale": "2x", "pt": 40},
    {"size": "76x76", "idiom": "ipad", "scale": "1x", "pt": 76},
    {"size": "76x76", "idiom": "ipad", "scale": "2x", "pt": 76},
    {"size": "83.5x83.5", "idiom": "ipad", "scale": "2x", "pt": 83.5},
]

# macOS
MAC_ICONS: List[Dict] = [
    {"size": "16x16", "idiom": "mac", "scale": "1x", "pt": 16},
    {"size": "16x16", "idiom": "mac", "scale": "2x", "pt": 16},
    {"size": "32x32", "idiom": "mac", "scale": "1x", "pt": 32},
    {"size": "32x32", "idiom": "mac", "scale": "2x", "pt": 32},
    {"size": "128x128", "idiom": "mac", "scale": "1x", "pt": 128},
    {"size": "128x128", "idiom": "mac", "scale": "2x", "pt": 128},
    {"size": "256x256", "idiom": "mac", "scale": "1x", "pt": 256},
    {"size": "256x256", "idiom": "mac", "scale": "2x", "pt": 256},
    {"size": "512x512", "idiom": "mac", "scale": "1x", "pt": 512},
    {"size": "512x512", "idiom": "mac", "scale": "2x", "pt": 512},
]

# watchOS
WATCH_ICONS: List[Dict] = [
    # Notification
    {"size": "24x24", "idiom": "watch", "scale": "2x", "pt": 24, "role": "notificationCenter", "subtype": "38mm"},
    {"size": "27.5x27.5", "idiom": "watch", "scale": "2x", "pt": 27.5, "role": "notificationCenter", "subtype": "42mm"},
    # Settings
    {"size": "29x29", "idiom": "watch", "scale": "2x", "pt": 29, "role": "companionSettings"},
    {"size": "29x29", "idiom": "watch", "scale": "3x", "pt": 29, "role": "companionSettings"},
    # App Launcher
    {"size": "40x40", "idiom": "watch", "scale": "2x", "pt": 40, "role": "appLauncher", "subtype": "38mm"},
    {"size": "44x44", "idiom": "watch", "scale": "2x", "pt": 44, "role": "appLauncher", "subtype": "40mm"},
    {"size": "46x46", "idiom": "watch", "scale": "2x", "pt": 46, "role": "appLauncher", "subtype": "41mm"},
    {"size": "50x50", "idiom": "watch", "scale": "2x", "pt": 50, "role": "appLauncher", "subtype": "44mm"},
    {"size": "51x51", "idiom": "watch", "scale": "2x", "pt": 51, "role": "appLauncher", "subtype": "49mm"},
    # Marketing
    {"size": "1024x1024", "idiom": "watch-marketing", "scale": "1x", "pt": 1024},
]

# Android
ANDROID_SIZES: List[Tuple[int, str]] = [
    (48, "mipmap-mdpi"),
    (72, "mipmap-hdpi"),
    (96, "mipmap-xhdpi"),
    (144, "mipmap-xxhdpi"),
    (192, "mipmap-xxxhdpi"),
    (512, "play_store"),
]

def _get_apple_icon_definitions(targets: List[str]) -> List[Dict]:
    """Get Apple icon definitions based on selected targets.
    
    Args:
        targets: List of target platforms (iphone, ipad, macos, watchos)
        
    Returns:
        List of icon definition dictionaries
    """
    definitions = []
    target_mapping = {
        "iphone": IPHONE_ICONS,
        "ipad": IPAD_ICONS,
        "macos": MAC_ICONS,
        "watchos": WATCH_ICONS,
    }
    
    for target in targets:
        if target in target_mapping:
            definitions.extend(target_mapping[target])
    
    return definitions


def _generate_apple_icon_filename(icon: Dict) -> str:
    """Generate a unique filename for an Apple icon.
    
    Args:
        icon: Icon definition dictionary
        
    Returns:
        Generated filename string
    """
            suffix_parts = [icon['idiom'], icon['size'], icon['scale']]
            if 'subtype' in icon:
                suffix_parts.append(icon['subtype'])
            elif 'role' in icon:
                suffix_parts.append(icon['role'])
            
    return f"icon_{'_'.join(suffix_parts)}.png"
            

def _calculate_pixel_size(icon: Dict) -> int:
    """Calculate pixel size from icon definition.
    
    Args:
        icon: Icon definition dictionary with 'scale' and 'pt' keys
        
    Returns:
        Pixel size as integer
    """
    scale_val = int(icon["scale"].replace("x", ""))
    return int(icon["pt"] * scale_val)


def _generate_apple_icons(original_img: Image.Image, output_dir: Path, targets: List[str]) -> None:
    """Generate Apple platform icons (iOS, iPadOS, macOS, watchOS).
    
    Args:
        original_img: Source PIL Image object
        output_dir: Output directory path
        targets: List of target platforms
    """
    apple_definitions = _get_apple_icon_definitions(targets)
    
    if not apple_definitions:
        return
    
    ios_output_dir = output_dir / "AppIcon.appiconset"
    ios_output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\n--- Generating Apple Icons in {ios_output_dir} ---")
    json_images_list = []
    
    for icon in apple_definitions:
        px_size = _calculate_pixel_size(icon)
        filename = _generate_apple_icon_filename(icon)
        filepath = ios_output_dir / filename
        
        try:
            resized_img = original_img.resize((px_size, px_size), Image.Resampling.LANCZOS)
            resized_img.save(filepath)
            
            # Build JSON entry
            json_entry = {
                "size": icon["size"],
                "idiom": icon["idiom"],
                "filename": filename,
                "scale": icon["scale"]
            }
            if "role" in icon:
                json_entry["role"] = icon["role"]
            if "subtype" in icon:
                json_entry["subtype"] = icon["subtype"]
            
            json_images_list.append(json_entry)
            print(f"Generated: {filename}")
        except Exception as e:
            print(f"Error generating {filename}: {e}")
            continue

        # Write Contents.json
        contents_json = {
            "images": json_images_list,
        "info": {"version": CONTENTS_JSON_VERSION, "author": "xcode"}
        }
    contents_path = ios_output_dir / "Contents.json"
    try:
        with contents_path.open("w", encoding="utf-8") as f:
            json.dump(contents_json, f, indent=2, ensure_ascii=False)
        print("-> Saved Contents.json")
    except Exception as e:
        print(f"Error saving Contents.json: {e}")


def _generate_android_icons(original_img: Image.Image, output_dir: Path) -> None:
    """Generate Android platform icons.
    
    Args:
        original_img: Source PIL Image object
        output_dir: Output directory path
    """
    android_output_dir = output_dir / "Android"
        print(f"\n--- Generating Android Icons in {android_output_dir} ---")
        
        for px_size, folder_name in ANDROID_SIZES:
            if folder_name == "play_store":
                save_dir = android_output_dir
                filename = "ic_launcher-web.png"
            else:
            save_dir = android_output_dir / folder_name
                filename = "ic_launcher.png"
                
        save_dir.mkdir(parents=True, exist_ok=True)
        filepath = save_dir / filename
                
        try:
            resized_img = original_img.resize((px_size, px_size), Image.Resampling.LANCZOS)
            resized_img.save(filepath)
            print(f"Generated: {folder_name}/{filename}")
        except Exception as e:
            print(f"Error generating {folder_name}/{filename}: {e}")


def generate_icons(source_image_path: str, targets: List[str]) -> None:
    """Generate icons for specified platforms.
    
    Args:
        source_image_path: Path to source image file
        targets: List of target platforms (iphone, ipad, macos, watchos, android)
    """
    source_path = Path(source_image_path)
    
    if not source_path.exists():
        print(f"Error: {source_image_path} not found.")
        return
    
    try:
        original_img = Image.open(source_path)
        # Validate image is square and has reasonable size
        if original_img.width != original_img.height:
            print(f"Warning: Image is not square ({original_img.width}x{original_img.height}). "
                  "Icons may appear distorted.")
        if original_img.width < 512:
            print(f"Warning: Source image is small ({original_img.width}x{original_img.height}). "
                  "Larger icons may appear blurry.")
    except Exception as e:
        print(f"Error opening image: {e}")
        return
    
    output_dir = Path(OUTPUT_DIR)
    
    # Generate Apple Icons if any are selected
    apple_targets = [t for t in targets if t in ["iphone", "ipad", "macos", "watchos"]]
    if apple_targets:
        _generate_apple_icons(original_img, output_dir, apple_targets)
    
    # Generate Android Icons if selected
    if "android" in targets:
        _generate_android_icons(original_img, output_dir)

    print(f"\nCompleted! Check the '{output_dir}' folder.")

def _parse_user_input(choice: str) -> List[str]:
    """Parse user input and return list of target platforms.
    
    Args:
        choice: User input string
        
    Returns:
        List of target platform strings
    """
    selected_options = re.split(r'[,\s]+', choice.strip().lower())
    
    if "a" in selected_options or "all" in selected_options:
        return ["iphone", "ipad", "macos", "watchos", "android"]
    
    mapping = {
        "1": "iphone",
        "2": "ipad",
        "3": "macos",
        "4": "watchos",
        "5": "android"
    }
    
    targets = [mapping[opt] for opt in selected_options if opt in mapping]
    return list(set(targets))  # Remove duplicates


def main() -> None:
    """Main entry point for the icon generator."""
    print("=== Icon Generator ===")
    print("Select target platforms (separated by space or comma):")
    print("1. iPhone")
    print("2. iPad")
    print("3. macOS")
    print("4. watchOS")
    print("5. Android")
    print("A. All of the above")
    
    choice = input("\nYour choice (e.g., '1, 5' or '1 2 3'): ").strip()
    targets = _parse_user_input(choice)
    
    if not targets:
        print("No valid selection. Exiting.")
        return

    print(f"Generating icons for: {', '.join(targets).upper()}")
    generate_icons(SOURCE_IMAGE, targets)

if __name__ == "__main__":
    main()