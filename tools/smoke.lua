-- Smoke test: `lovec . --smoke` drives the game through its screens,
-- saves screenshots to the save folder (smoke_*.png) and quits.
-- Uses a separate save identity so real saves are untouched.
local Smoke = {}

local steps = {}
local waitFrames = 0
local game, inject

local function step(fn) steps[#steps + 1] = fn end
local function shot(name)
    step(function() love.graphics.captureScreenshot("smoke_" .. name .. ".png") end)
end
local function press(cmd) step(function() inject(cmd) end) end

function Smoke.setup(g, injectFn)
    game, inject = g, injectFn
    love.filesystem.setIdentity("GuessWordSmoke")
    for _, f in ipairs(love.filesystem.getDirectoryItems("")) do love.filesystem.remove(f) end

    local Save = require("src.save")
    Save.load()

    shot("1_menu")
    press({ type = "mousemove", x = 200, y = 190 })     -- hover "New game"
    shot("2_menu_hover")
    press({ type = "mousepress", x = 200, y = 190 })     -- open difficulty menu
    shot("3_difficulty")
    press("accept")                                      -- Normal is preselected
    shot("4_gameplay")
    step(function()
        -- Open every letter of the word except one, plus a few wrong ones.
        local s = game.state
        local word = s.word
        for i = 1, 26 do
            local b = s.letterButtons[i]
            if word:find(b.letter, 1, true) and b.letter ~= word:sub(1, 1) then b:click() end
        end
        for i = 1, 26 do
            local b = s.letterButtons[i]
            if not word:find(b.letter, 1, true) and b.enabled then b:click() break end
        end
    end)
    press("right")
    shot("5_gameplay_progress")
    step(function()
        local s = game.state
        for i = 1, 26 do
            if s.letterButtons[i].letter == s.word:sub(1, 1) then s.letterButtons[i]:click() end
        end
    end)
    shot("6_win")
    press({ type = "mousepress", x = 20, y = 20 })       -- click outside: clears the selection
    press("right")                                       -- selects the first button again
    press("accept")                                      -- next level (Play)
    shot("7_next_level")
    step(function()
        local s = game.state
        local i = 0
        while s.canvas == s.grid do
            i = i + 1
            local b = s.letterButtons[i]
            if not s.word:find(b.letter, 1, true) then b:click() end
        end
    end)
    shot("8_game_over")
    press("accept")                                      -- home
    shot("9_menu_after")
    step(function()
        require("src.save").user.culture = "ru"
        game:switch(require("src.states.splash")(game))
        game.state.ui:open(game.state.ui.menus[2])
    end)
    shot("10_ru_difficulty")
    step(function() love.event.quit() end)
end

function Smoke.update()
    if waitFrames > 0 then waitFrames = waitFrames - 1 return end
    local fn = table.remove(steps, 1)
    if fn then fn() end
    waitFrames = 3
end

return Smoke
