# 环境踩坑（macOS 构建 · 2026-09-14 实测）

> 本文件由 `flutter-mentor-knowledge/SKILL.md` 拆出（2026-12-11，正文逐字保留，各节先后顺序不变）。文中若有「教学铁律」「上方铁律」，指 `flutter-mentor-knowledge/SKILL.md` 的教学铁律节；文中的「该学员」指 2026-09 月原课程的学习者，只是教训的出处标注，规则本身对任何学员通用；文中 `shared/…` 一律相对 `/Volumes/external/learning/flutter-learning/`。

## 环境踩坑（macOS 构建 · 2026-09-14 实测）

**Xcode 27.0 要求 macOS 部署目标 ≥ 12.0**，而 `flutter create` 的 macOS 模板仍写 `MACOSX_DEPLOYMENT_TARGET = 10.15` → 学员一跑就 `BUILD FAILED`，报错原文：
`error: The macOS deployment target 'MACOSX_DEPLOYMENT_TARGET' is set to 10.15, but the range of supported deployment target versions is 12.0 to 27.0.x. (in target 'Flutter Assemble' / 'Runner' from project 'Runner')`
- **修**：`bash /Volumes/external/learning/flutter-learning/shared/tools/fix_macos_deploy_target.sh`（把 `macos/Runner.xcodeproj/project.pbxproj` 里 3 处改成 12.0；无插件项目没有 Podfile，不用动）
- **验证**：`cd <项目> && flutter build macos --debug` → `✓ Built build/macos/Build/Products/Debug/<name>.app`
- **纪律**：**给学员 `flutter create` 新项目后必须跑一次这个脚本**，否则下次他 `flutter run -d macos` 会撞同一面墙；学员报“Build process failed”时先查这条，不要怀疑他的 Dart 代码。
