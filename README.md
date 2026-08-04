# Create Math Explainer Video

一个面向 Codex 的开源 Skill：把数学题、题目截图或已有解答制作成中文可视化讲解视频。

它先独立解题并补全核心推导，再生成分镜、LaTeX 公式、数学图形、中文配音和 1280×720 MP4。当前版本为 **v1.0**，已经过函数、解析几何、行程应用题等实际题目测试。

## 主要特性

- 独立验题，不盲从用户提供的答案
- 补全核心代数步骤，同时按题型控制证明深度
- 选择填空题强调逻辑闭环，避免不必要的形式化验证
- 中文使用宋体，所有数学字符统一使用 LaTeX
- 多步推导采用持续保留的“累计黑板”
- 支持函数图像、解析几何、平面几何、区间与动态点线
- 中文旁白按真实音频时长驱动画面
- 内置动态连线、公式碰撞、字号、边距与编码检查规则

## 仓库结构

    create-math-explainer-video/
    ├── README.md
    ├── LICENSE
    ├── requirements.txt
    ├── package.json
    └── create-math-explainer-video/
        ├── SKILL.md
        ├── agents/
        ├── assets/
        ├── references/
        └── scripts/

仓库根目录用于开源说明；内层同名目录才是可直接安装的 Skill，本体中不包含额外说明文件。

## 安装

    git clone https://github.com/gentleleaf/create-math-explainer-video.git
    cd create-math-explainer-video

    python3 -m pip install -r requirements.txt
    npm install
    npx playwright install chromium

    mkdir -p ~/.codex/skills
    cp -R create-math-explainer-video ~/.codex/skills/

还需要安装 FFmpeg。macOS 可以使用：

    brew install ffmpeg

当前模板优先使用 macOS 自带的 Songti 字体。Linux 或 Windows 用户需要把模板中的 **SONGTI** 路径改为本机可用的中文宋体。

## 使用

在 Codex 中上传题目图片或输入题目，然后调用：

    $create-math-explainer-video 把这道题做成中文讲解视频

Skill 默认交付：

- H.264 / AAC、1280×720、24 fps 的 MP4
- 问题专用 Python 源脚本
- LaTeX 公式素材、旁白时间轴与分镜记录

## 设计原则

1. 数学正确优先于动画效果。
2. 核心推导不跳步，但不为选择填空题增加喧宾夺主的辅助证明。
3. 统一字号；页面放不下就分页，不缩小公式。
4. 动态图形必须持续重绘，连线不能在点移动或对象变换后消失。
5. 每道题在交付前检查关键帧、公式边界和最终编码。

## License

[MIT](LICENSE)
