from PIL import Image, ImageDraw, ImageFont
import os

# Create PNG versions of all logos
def create_zee_tamil_png():
    img = Image.new('RGBA', (400, 150), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Try to use a bold font, fallback to default if not available
    try:
        font_large = ImageFont.truetype("arial.ttf", 48)
        font_small = ImageFont.truetype("arial.ttf", 24)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Zee Tamil colors - orange theme
    orange = (255, 165, 0)
    
    # Draw "Zee" text
    draw.text((50, 40), "Zee", font=font_large, fill=orange)
    # Draw "TAMIL" text
    draw.text((180, 50), "TAMIL", font=font_small, fill=orange)
    
    img.save("zee_tamil.png")

def create_sun_tv_png():
    img = Image.new('RGBA', (300, 100), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype("arial.ttf", 36)
    except:
        font = ImageFont.load_default()
    
    # Sun TV colors - orange/yellow theme
    orange = (255, 140, 0)
    
    # Draw sun symbol (circle with rays)
    center_x, center_y = 60, 50
    radius = 25
    draw.ellipse([center_x-radius, center_y-radius, center_x+radius, center_y+radius], fill=orange)
    
    # Draw rays
    for i in range(8):
        angle = i * 45
        import math
        x1 = center_x + radius * math.cos(math.radians(angle))
        y1 = center_y + radius * math.sin(math.radians(angle))
        x2 = center_x + (radius + 15) * math.cos(math.radians(angle))
        y2 = center_y + (radius + 15) * math.sin(math.radians(angle))
        draw.line([x1, y1, x2, y2], fill=orange, width=3)
    
    # Draw "SUN TV" text
    draw.text((120, 30), "SUN TV", font=font, fill=orange)
    
    img.save("sun_tv.png")

def create_ktv_png():
    img = Image.new('RGBA', (200, 100), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype("arial.ttf", 32)
    except:
        font = ImageFont.load_default()
    
    # KTV colors - red theme
    red = (255, 23, 68)
    
    # Draw background circle
    center_x, center_y = 100, 50
    radius = 40
    draw.ellipse([center_x-radius, center_y-radius, center_x+radius, center_y+radius], fill=red)
    
    # Draw "KTV" text in white
    draw.text((70, 35), "KTV", font=font, fill=(255, 255, 255))
    
    img.save("ktv.png")

def create_news_channel_png():
    img = Image.new('RGBA', (300, 100), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    try:
        font_large = ImageFont.truetype("arial.ttf", 24)
        font_small = ImageFont.truetype("arial.ttf", 18)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # News channel colors - pink/magenta theme
    pink = (233, 30, 99)
    
    # Draw background rectangle
    draw.rectangle([20, 20, 280, 80], fill=pink)
    
    # Draw globe icon
    center_x, center_y = 60, 50
    radius = 15
    draw.ellipse([center_x-radius, center_y-radius, center_x+radius, center_y+radius], 
                outline=(255, 255, 255), width=2)
    # Globe lines
    draw.arc([center_x-radius, center_y-radius, center_x+radius, center_y+radius], 
             0, 180, fill=(255, 255, 255), width=2)
    draw.line([center_x, center_y-radius, center_x, center_y+radius], fill=(255, 255, 255), width=2)
    
    # Draw "NEWS" text
    draw.text((100, 35), "NEWS", font=font_large, fill=(255, 255, 255))
    # Draw "CHANNEL" text
    draw.text((100, 55), "CHANNEL", font=font_small, fill=(255, 255, 255))
    
    img.save("news_channel.png")

# Create all PNG logos
if __name__ == "__main__":
    create_zee_tamil_png()
    create_sun_tv_png()
    create_ktv_png()
    create_news_channel_png()
    print("All PNG logos created successfully!")
