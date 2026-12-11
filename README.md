# Guess Word — LÖVE edition

Port of the MonoGame project [Guess Word MG](https://github.com/dimeodd/Quiz-Game-MG) to [LÖVE](https://love2d.org) 11.5.

## Controls

| Button | Keyboard | Action |
|--|--|--|
| D-Pad Up | Up arrow | Up |
| D-Pad Down | Down arrow | Down |
| D-Pad Left | Left arrow | Left |
| D-Pad Right | Right arrow  | Right |
| A | Enter | Accept |
| B | Esc | Back |

## Run

```
"C:\Program Files\LOVE\love.exe" .
```

Smoke test (plays through every screen, saves `smoke_*.png` to `%APPDATA%\LOVE\GuessWordSmoke`, then quits):

```
"C:\Program Files\LOVE\lovec.exe" . --smoke
```

## Handheld (muOS / PortMaster)

Build with `python tools/build_portmaster.py`

## Layout

| Path | Ported from |
| --- | --- |
| `main.lua`, `conf.lua` | `GuessWordGame.cs` (640×480 design size, letterbox scaling) |
| `src/gfx/atlas.lua` | `Resource/TextureAtlasManager.cs`; frames read from `assets/images/atlas.json` |
| `src/gfx/sprite.lua` | `Sprite.cs`, `NineSliceSprite.cs` (centers are relative to the frame) |
| `src/assets.lua` | `AssName.cs`, `DefStyle.cs` (fonts, colors) |
| `src/input.lua` | `InputManager`, `UIMapper`, `BaseInputMapper` (keyboard, gamepad, mouse) |
| `src/ui/*` | `BaseUIElement`, `Button`, `Panel`, `PanelLabel`, `TextObject`, `HeaderObject`, `ColoredRect`, `EndScreen` |
| `src/menu/menu.lua` | `TodoButton`, `BaseMenu`, `UIController`, `MainMenu`, `SubMenu` |
| `src/states/splash.lua` | `SplashV2State.cs` |
| `src/states/gameplay.lua` | `GameplayState.cs` |
| `src/levels.lua`, `src/data/words.lua` | `LevelReader.cs`, `LevelData.cs` |
| `src/save.lua` | `SaveManager`, `GameData`, `UserData` (JSON in the LÖVE save folder) |
| `src/i18n.lua`, `src/lang/*.lua` | `Resources.resx`, `Resources.ru.resx` |

Not ported (unused by the game): particles, collisions, animations, sound, `DevState`, `TestUIState`, the Legacy UI.


## AI usage

AI was used to convert my C# project to Love2d.
