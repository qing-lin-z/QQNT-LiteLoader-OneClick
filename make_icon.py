from PIL import Image, ImageDraw

S = 256
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

d.rounded_rectangle([8, 8, S - 8, S - 8], radius=52, fill=(32, 116, 232, 255))
d.rounded_rectangle([8, 8, S - 8, S - 8], radius=52, outline=(255, 255, 255, 60), width=3)

# 白色闪电状拼接符号，示意“加载 + 补丁”
d.polygon([(150, 44), (86, 136), (126, 136), (104, 212), (172, 112), (130, 112)], fill=(255, 255, 255, 255))
d.rounded_rectangle([62, 196, 194, 214], radius=9, fill=(255, 214, 64, 255))

img.save("ll_icon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("icon ok")
