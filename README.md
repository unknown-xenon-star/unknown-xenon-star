<div align="center">

# `XENON`

```text
 ██╗  ██╗███████╗███╗   ██╗ ██████╗ ███╗   ██╗
 ╚██╗██╔╝██╔════╝████╗  ██║██╔═══██╗████╗  ██║
  ╚███╔╝ █████╗  ██╔██╗ ██║██║   ██║██╔██╗ ██║
  ██╔██╗ ██╔══╝  ██║╚██╗██║██║   ██║██║╚██╗██║
 ██╔╝ ██╗███████╗██║ ╚████║╚██████╔╝██║ ╚████║
 ╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═══╝
```

**AI · COMPUTER VISION · ROBOTICS · SYSTEMS**

*Building intelligent systems from pixels to motion.*

</div>

---

### `xenon@github ~ $ ./contributions.sh`

<div align="center">

<img src="./contrib-heatmap.svg" alt="XENON's GitHub contribution graph, auto-refreshed daily" width="100%"/>

</div>

---

### `xenon@github ~ $ whoami`

<table>
<tr>
<td width="50%" valign="top">

```text
name      : XENON
role      : AI & Robotics Builder
focus     : perception → computation → motion
location  : India
status    : building, testing, breaking

$ cat interests.txt
Computer Vision    →  3D Perception
Robotics           →  Autonomous Systems
AI / LLMs          →  Local Intelligence
Embedded Systems   →  Hardware + Software
```

I focus on understanding systems from their underlying algorithms to their implementation rather than treating tools as black boxes.

</td>
<td width="50%" valign="top" align="center">

<img src="https://github-readme-stats.vercel.app/api?username=unknown-xenon-star&show_icons=true&hide_border=true&theme=transparent&title_color=58A6FF&text_color=8B949E&icon_color=58A6FF" alt="GitHub statistics" width="100%"/>

<img src="https://streak-stats.demolab.com?user=unknown-xenon-star&theme=transparent&hide_border=true" alt="GitHub streak" width="100%"/>

</td>
</tr>
</table>

---

### `xenon@github ~ $ ./links.sh`

**Computer Vision Engineer · Roboticist · Local-AI Tinkerer**

[![GitHub](https://img.shields.io/badge/GitHub-unknown--xenon--star-0d1117?style=for-the-badge&logo=github&logoColor=white)](https://github.com/unknown-xenon-star)
[![Python](https://img.shields.io/badge/Python-0d1117?style=for-the-badge&logo=python&logoColor=3776AB)](https://python.org)
[![C++](https://img.shields.io/badge/C%2B%2B-0d1117?style=for-the-badge&logo=cplusplus&logoColor=00599C)](https://isocpp.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-0d1117?style=for-the-badge&logo=opencv&logoColor=5C3EE8)](https://opencv.org)

---

### `xenon@github ~ $ ps aux | grep building`

<table>
<tr>
<td width="50%" valign="top">

#### 👁️ Stereo Vision

```text
Stereo Cameras
      ↓
Rectification
      ↓
Disparity
      ↓
Depth Estimation
      ↓
Confidence Fusion
```

- StereoBM / StereoSGBM
- Dynamic-baseline depth estimation
- Left-right consistency
- Depth confidence
- 3D reconstruction

</td>
<td width="50%" valign="top">

#### 🚁 Autonomous Navigation

```text
Camera + IMU
      ↓
Visual Odometry
      ↓
Sensor Fusion
      ↓
SLAM
      ↓
Navigation
```

- GPS-free navigation
- Visual-inertial odometry
- IMU integration
- 3D mapping
- Autonomous robotics

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 🧠 Local AI

```text
Models
  ↓
Inference
  ↓
Agents
  ↓
Tool Calling
  ↓
Intelligent Systems
```

Exploring lightweight local inference, LLM internals, model optimization, and agentic architectures.

</td>
<td width="50%" valign="top">

#### 🤖 Embedded Robotics

```text
Sensors
   ↓
Microcontroller
   ↓
Control Loop
   ↓
Actuators
```

STM32 · ESP32 · PID Control · Motor Drivers · Sensor Integration

</td>
</tr>
</table>

---

### `xenon@github ~ $ ls ./stack`

```text
languages/    python  c++  c  javascript
ai_cv/        pytorch  opencv  yolo  numpy
robotics/     linux  cuda  git  stm32  esp32
```

![Python](https://img.shields.io/badge/Python-111?style=flat-square&logo=python)
![C++](https://img.shields.io/badge/C%2B%2B-111?style=flat-square&logo=cplusplus)
![C](https://img.shields.io/badge/C-111?style=flat-square&logo=c)
![JavaScript](https://img.shields.io/badge/JavaScript-111?style=flat-square&logo=javascript)
![PyTorch](https://img.shields.io/badge/PyTorch-111?style=flat-square&logo=pytorch)
![OpenCV](https://img.shields.io/badge/OpenCV-111?style=flat-square&logo=opencv)
![YOLO](https://img.shields.io/badge/YOLO-111?style=flat-square)
![NumPy](https://img.shields.io/badge/NumPy-111?style=flat-square&logo=numpy)
![Linux](https://img.shields.io/badge/Linux-111?style=flat-square&logo=linux)
![CUDA](https://img.shields.io/badge/CUDA-111?style=flat-square&logo=nvidia)
![Git](https://img.shields.io/badge/Git-111?style=flat-square&logo=git)
![STM32](https://img.shields.io/badge/STM32-111?style=flat-square)
![ESP32](https://img.shields.io/badge/ESP32-111?style=flat-square&logo=espressif)

<div align="center">

<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=unknown-xenon-star&layout=compact&hide_border=true&theme=transparent&title_color=58A6FF&text_color=8B949E" alt="Most used languages" height="170"/>

</div>

---

### `xenon@github ~ $ cat selected_work.md`

#### ◉ Dynamic-Baseline Stereo Vision

**Confidence-aware depth estimation with adaptive feedback.**

```text
             Stereo Input
             /          \
            ↓            ↓
        Disparity     Confidence
            ↓            ↑
       Depth Estimate    ├─ LR Consistency
            ↓            ├─ Texture
            │            ├─ Gradient
            │            └─ Matching Quality
            │                    ↓
            └──────────→ Fused Confidence
                                ↓
                         Adaptive Feedback
```

Focus areas: disparity quality, confidence fusion, camera calibration, and confidence-driven baseline adjustment.

#### ◉ GPS-Free Drone Navigation

Exploring a perception and navigation pipeline:

`Camera → VIO → Sensor Fusion → SLAM → 3D Mapping → Navigation`

#### ◉ Lightweight Local AI

- Local LLM inference
- Model quantization and optimization
- Agentic workflows and tool calling
- Lightweight model deployment
- AI model internals
- AI-assisted development

---

### `xenon@github ~ $ tree ./research_interests`

```text
research_interests/
├── computer_vision/
│   ├── stereo_vision
│   ├── depth_estimation
│   ├── visual_odometry
│   ├── slam
│   └── 3d_reconstruction
├── artificial_intelligence/
│   ├── deep_learning
│   ├── transformers_llms
│   ├── ai_agents
│   └── model_optimization
└── robotics_control/
    ├── autonomous_navigation
    ├── sensor_fusion
    ├── embedded_control
    └── human_machine_interaction
```

---

<div align="center">

```text
$ ./loop.sh
BUILD → TEST → BREAK → UNDERSTAND → REBUILD
```

**⚡ Build it. Understand it. Break it.**

[![GitHub](https://img.shields.io/badge/GitHub-111?style=for-the-badge&logo=github)](https://github.com/unknown-xenon-star)

</div>
