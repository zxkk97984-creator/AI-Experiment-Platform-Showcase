# 人工智能基础实验平台 · 项目展示

面向人工智能、机器学习与 Python 编程教学的实验平台，覆盖课程学习、在线实验、作业考试、自动评测和成绩反馈。

## 教学流程

```text
教师发布课程和任务 → 学生在线实验并提交 → 自动评测 → 教师复核 → 发布成绩
```

| 角色 | 主要能力 |
| --- | --- |
| 学生 | 课程学习、Notebook 实验、作业考试、练习与成绩反馈 |
| 教师 | 课程和实验模板维护、课堂任务发布、提交复核、成绩簿 |
| 管理员 | 账号与班级管理、教学安排、运行环境和系统治理 |

## 系统架构

| 层次 | 技术与职责 |
| --- | --- |
| 交互 | Vue 3、Vite 和 CodeMirror 提供学习、编辑及管理界面 |
| 业务 | FastAPI 处理课程、班级、任务和提交，MySQL 保存业务数据 |
| 执行 | Redis 协助异步任务协调，独立 Worker 调度由 Docker 隔离的实验环境 |
| 复核 | 自动评测形成反馈，教师可复核成绩后发布 |

## 运行流程示例

需要 Python 3.10 或更高版本。示例使用虚构的学生编号和成绩，演示教师复核与发布流程。

```bash
python demo.py
```

生产平台的课程资料、题库、部署配置和实现保存在私有开发仓库。

## Copyright & Usage

Copyright © 2026 [Copyright Holder]. All Rights Reserved.

This repository is publicly available for viewing and evaluation on GitHub.

Except as permitted by applicable law and GitHub's Terms of Service, no license or other permission is granted to use, reproduce, modify, distribute, sublicense, or commercially exploit any part of this repository without prior written permission from the copyright holder.

For commercial licensing or other permissions, please contact the copyright holder.

Third-party components remain subject to their respective licenses.

## 版权与使用声明

Copyright © 2026 [版权持有人]. 保留所有权利。

本仓库公开用于项目展示、技术交流和学习参考。

除适用法律及 GitHub 平台条款允许的范围外，未经版权持有人事先书面许可，任何个人或组织均不得擅自复制、修改、分发、再许可或将本项目代码及相关原创内容用于商业用途。

如需商业授权或其他使用许可，请事先联系版权持有人。

本项目中涉及的第三方组件、依赖和素材，仍遵循其各自适用的许可证及授权协议。
