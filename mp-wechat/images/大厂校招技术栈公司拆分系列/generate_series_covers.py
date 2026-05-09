from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


ROOT = Path("/home/lpzone/auto-claude-writing-agent-pub")
BASE = ROOT / "mp-wechat" / "images" / "大厂校招技术栈公司拆分系列-封面母版-v1.png"
OUT_ROOT = ROOT / "mp-wechat" / "images" / "大厂校招技术栈公司拆分系列"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


COMPANY_ITEMS = [
    ("01-腾讯", "腾讯校招技术栈怎么选", "这 5 条线，根本不是一套打法"),
    ("02-阿里", "阿里校招技术栈怎么选", "别再只背 Java 八股了"),
    ("03-字节", "字节校招技术栈怎么选", "别把它准备成腾讯平替"),
    ("04-华为", "华为校招技术栈怎么选", "别再只盯机考了"),
    ("05-小米", "小米校招技术栈怎么选", "别再把它当手机厂了"),
    ("06-OPPO", "OPPO校招技术栈怎么选", "先定岗，再用力"),
    ("07-vivo", "vivo校招技术栈怎么选", "别先乱刷题"),
    ("11-百度", "百度校招技术栈怎么选", "别把它准备成老牌大厂平替"),
    ("12-京东", "京东校招技术栈怎么选", "别再只背分布式锁了"),
    ("13-快手", "快手校招技术栈怎么选", "别再只刷 Go 八股了"),
    ("14-拼多多", "拼多多校招技术栈怎么选", "高薪背后是底层和高并发压力"),
    ("15-蚂蚁", "蚂蚁校招技术栈怎么选", "钱不能出错，所以打法不一样"),
    ("16-携程", "携程校招技术栈怎么选", "别把它当热身厂"),
    ("17-小红书", "小红书校招技术栈怎么选", "别把它当普通内容公司"),
    ("18-B站", "B站校招技术栈怎么选", "别把它当普通内容公司"),
    ("19-滴滴", "滴滴校招技术栈怎么选", "别按普通互联网公司准备"),
    ("20-美团", "美团校招技术栈怎么选", "别只刷题"),
    ("21-科大讯飞", "科大讯飞校招技术栈怎么选", "别把它当纯互联网公司"),
    ("22-微软", "微软校招技术栈怎么选", "别把它当纯刷题公司"),
    ("23-米哈游", "米哈游校招技术栈怎么选", "别按互联网公司准备"),
    ("24-地平线", "地平线校招技术栈怎么选", "别按互联网算法岗准备"),
    ("25-Momenta", "Momenta校招技术栈怎么选", "别按互联网公司准备"),
    ("26-小鹏", "小鹏校招技术栈怎么选", "别按互联网算法岗准备"),
    ("27-理想", "理想校招技术栈怎么选", "别只背现代C++"),
    ("28-文远知行", "文远知行校招技术栈怎么选", "别只会讲模型原理"),
    ("29-大疆", "大疆校招技术栈怎么选", "别只把它当无人机公司"),
    ("30-宇树科技", "宇树校招技术栈怎么选", "别只会讲具身智能"),
    ("31-优必选", "优必选校招技术栈怎么选", "别只会聊人形机器人"),
    ("32-追觅科技", "追觅校招技术栈怎么选", "别把它当普通家电公司"),
]

COMPARE_ITEMS = [
    ("08-后端方向", "后端方向校招怎么选", "腾讯、阿里、字节、京东、拼多多"),
    ("09-客户端方向", "客户端方向校招怎么选", "腾讯、小米、OPPO、vivo、华为"),
    ("10-C++系统方向", "C++ / 系统方向校招怎么选", "华为、腾讯、百度、地平线、Momenta"),
]


def draw_cover(folder: str, title: str, subtitle: str) -> None:
    img = Image.open(BASE).convert("RGBA")
    draw = ImageDraw.Draw(img, "RGBA")

    # Title block to improve readability.
    draw.rounded_rectangle((70, 70, 870, 360), radius=34, fill=(8, 24, 44, 200))
    draw.rounded_rectangle((70, 390, 760, 510), radius=26, fill=(255, 255, 255, 210))

    title_font = ImageFont.truetype(FONT_BOLD, 72)
    subtitle_font = ImageFont.truetype(FONT_BOLD, 34)
    tag_font = ImageFont.truetype(FONT_REG, 22)

    draw.text((110, 110), title, font=title_font, fill=(245, 248, 252, 255))
    draw.text((110, 420), subtitle, font=subtitle_font, fill=(22, 42, 64, 255))
    draw.text((112, 80), "CS攻城狮｜校招技术栈系列", font=tag_font, fill=(124, 180, 228, 255))

    out_dir = OUT_ROOT / folder
    out_dir.mkdir(parents=True, exist_ok=True)
    img.save(out_dir / "01-封面图.png")


def write_prompts() -> None:
    prompt_path = OUT_ROOT / "prompts.md"
    lines = [
        "# 大厂校招技术栈公司拆分系列封面说明",
        "",
        "- 母版来源：`mp-wechat/images/大厂校招技术栈公司拆分系列-封面母版-v1.png`",
        "- 方式：在统一母版上叠加中文标题、副标题，保持系列视觉统一。",
        "- 尺寸：1672x941，适合公众号 16:9 封面。",
        "",
        "## 已生成公司封面",
    ]
    for folder, title, subtitle in COMPANY_ITEMS:
        lines.append(f"- `{folder}`：{title}｜{subtitle}")
    lines.append("")
    lines.append("## 已生成横向稿封面")
    for folder, title, subtitle in COMPARE_ITEMS:
        lines.append(f"- `{folder}`：{title}｜{subtitle}")
    prompt_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    for folder, title, subtitle in COMPANY_ITEMS + COMPARE_ITEMS:
        draw_cover(folder, title, subtitle)
    write_prompts()


if __name__ == "__main__":
    main()
