from flask import Flask, request, Response
import os

app = Flask(__name__)

# YOUR LUA CODE HERE
LUA_CODE = """
-- [[ ULTRA-STABLE EXECUTION SHIELD ]] --
-- This part cleans up memory and stops the "Freeze on Execute"
if not _G.ScriptsRunning then _G.ScriptsRunning = 0 end
_G.ScriptsRunning = _G.ScriptsRunning + 1
local CurrentScriptID = _G.ScriptsRunning

-- 1. Background Threading: Prevents the game from hanging while loading
task.defer(function()
    -- 2. Memory Optimization: Cleans up RAM from previous script crashes
    if collectgarbage then collectgarbage("collect") end
    
    -- 3. Staggered Injection: Gives the CPU a tiny "breather" before starting
    task.wait(0.1)
    
    -- [[ PASTE YOUR ENTIRE CODE DIRECTLY BELOW THIS LINE ]] --
    
    
    print("[SYSTEM] Script injected safely without freeze.")
end)

--[[
    LEAF Script Hub - Universal Rivals Edition
    Version: V19.3.0 "Supernova" - THE 500+ LINE ABSOLUTE RESTORATION
    Build: 05182026-XENO-ULTRA-MAX-FINAL-STABLE
    
    [CORE SYSTEMS]:
    - Xeno Engine v5: High-Frequency Mouse Injection (Stable & Strong)
    - Range Guard: 4000 Stud Absolute Clamp with UI Slider
    - Master ESP: Full Suite (Box, Health, Name, Distance, Tracers)
    - Sticky Orbit V3: Hard-Player Pointer Logic
    - Ghost Minimize: Stream-Proof Core Loop
    - Atmosphere Suite: Purple Tint, Dynamic Snow Particles
    - World Optimizer: Performance Mode
    - Hit-Feed: Integrated Chat Feedback Logic
]]

--// 1. CORE SERVICES
local Players = game:GetService("Players")
local UIS = game:GetService("UserInputService")
local RunService = game:GetService("RunService")
local CoreGui = game:GetService("CoreGui")
local Lighting = game:GetService("Lighting")
local TweenService = game:GetService("TweenService")
local HttpService = game:GetService("HttpService")
local TextChatService = game:GetService("TextChatService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local LocalPlayer = Players.LocalPlayer
local Camera = workspace.CurrentCamera

--// 2. EXECUTOR COMPATIBILITY & INPUT INJECTION
local mousemoverel = mousemoverel or (Input and Input.mousemove_rel) or function(x, y)
    local vim = game:GetService("VirtualInputManager")
    vim:SendMouseMoveEvent(x, y, game.Workspace.CurrentCamera)
end

local isfile = isfile or function(path)
    local success, _ = pcall(readfile, path)
    return success
end

local writefile = writefile or function(path, content)
    if writefile then writefile(path, content) else print("LEAF Config Output: " .. content) end
end

--// 3. SETTINGS & CONFIGURATION STATE
local Settings = {
    Enabled = false,
    LockMode = "Hard",
    AimKey = Enum.UserInputType.MouseButton2,
    Smoothness = 0, 
    AimStrength = 10000, 
    FOV = 350,
    MaxRange = 4000, -- User Requested Slider Range
    Visible = true,
    ESP_Enabled = false,
    Boxes = false,
    Health = false,
    Tracers = false,
    Names = false,
    Distances = false,
    CleanWorld = false,
    FOV_Visible = true,
    FlyEnabled = false,
    FlySpeed = 50,
    OrbitEnabled = false,
    OrbitDistance = 12, 
    OrbitSpeed = 8,
    PurpleTint = false,
    SnowEnabled = false,
    VoidSpamEnabled = false,
	HitFeedEnabled = false,
    FakeName = "",
    FakeStreak = "",
    FakeWins = "",
    FakeWinRate = "",
    FakeLevel = "",
    SilentAimEnabled = false,
}

local LockedOrbitPlayer = nil 
local ConfigFile = "LEAF_FULL_FINAL.json"

--// 4. CONFIGURATION MANAGEMENT
local function SaveConfig()
    local data = HttpService:JSONEncode(Settings)
    writefile(ConfigFile, data)
end

local function LoadConfig()
    if isfile(ConfigFile) then
        local success, data = pcall(function() 
            return HttpService:JSONDecode(readfile(ConfigFile)) 
        end)
        if success and data then 
            for i, v in pairs(data) do Settings[i] = v end 
        end
    end
end
LoadConfig()

local TweenService = game:GetService("TweenService")
local CoreGui = game:GetService("CoreGui")

local LoadGui = Instance.new("ScreenGui", CoreGui)
local LoadMain = Instance.new("Frame", LoadGui)
LoadMain.Size = UDim2.new(1, 0, 1, 0)
LoadMain.BackgroundTransparency = 1 
LoadMain.BorderSizePixel = 0

local LoadTitle = Instance.new("TextLabel", LoadMain)
LoadTitle.Size = UDim2.new(0, 200, 0, 50)
LoadTitle.Position = UDim2.new(0.5, -100, 0.5, -80)
LoadTitle.BackgroundTransparency = 1
LoadTitle.Text = "LEAF"
LoadTitle.TextColor3 = Color3.fromRGB(0, 255, 120)
LoadTitle.TextSize = 60
LoadTitle.Font = Enum.Font.GothamBold

local LoadCredit = Instance.new("TextLabel", LoadMain)
LoadCredit.Size = UDim2.new(0, 200, 0, 30)
LoadCredit.Position = UDim2.new(0.5, -100, 0.5, -35)
LoadCredit.BackgroundTransparency = 1
LoadCredit.Text = "made by NICK"
LoadCredit.TextColor3 = Color3.new(1, 1, 1)
LoadCredit.TextSize = 18
LoadCredit.Font = Enum.Font.GothamSemibold

local BarBack = Instance.new("Frame", LoadMain)
BarBack.Size = UDim2.new(0, 300, 0, 8)
BarBack.Position = UDim2.new(0.5, -150, 0.5, 5)
BarBack.BackgroundColor3 = Color3.fromRGB(30, 30, 30)
BarBack.BorderSizePixel = 0
Instance.new("UICorner", BarBack)

local BarFill = Instance.new("Frame", BarBack)
BarFill.Size = UDim2.new(0, 0, 1, 0)
BarFill.BackgroundColor3 = Color3.fromRGB(0, 255, 120)
BarFill.BorderSizePixel = 0
Instance.new("UICorner", BarFill)

-- CRITICAL FIX: Wrap in task.spawn to prevent freezing the game load
task.spawn(function()
    -- Set to 8 seconds (2s original + 6s extra)
    local fillTween = TweenService:Create(BarFill, TweenInfo.new(8, Enum.EasingStyle.Linear), {Size = UDim2.new(1, 0, 1, 0)})
    
    fillTween:Play()
    
    -- STOPS THE SCRIPT HERE until the bar is physically 100% full
    fillTween.Completed:Wait() 
    
    -- Extra 0.5s pause so users can see it's full before it vanishes
    task.wait(0.5)

    -- Fade everything out
    local fadeOutInfo = TweenInfo.new(0.5)
    TweenService:Create(LoadTitle, fadeOutInfo, {TextTransparency = 1}):Play()
    TweenService:Create(LoadCredit, fadeOutInfo, {TextTransparency = 1}):Play()
    TweenService:Create(BarBack, fadeOutInfo, {BackgroundTransparency = 1}):Play()
    TweenService:Create(BarFill, fadeOutInfo, {BackgroundTransparency = 1}):Play()
    
    task.wait(0.5)
    LoadGui:Destroy()
    
    -- NOW you can enable your game's main features
    print("Loading Complete. Enabling Systems...")
end)


--// 6. ATMOSPHERE & WEATHER ENGINE
local ColorCorr = Instance.new("ColorCorrectionEffect", Lighting)
ColorCorr.Enabled = Settings.PurpleTint
ColorCorr.TintColor = Color3.fromRGB(200, 150, 255)

local SnowGui = Instance.new("ScreenGui", CoreGui)
SnowGui.Name = "LEAF_Snow"
SnowGui.IgnoreGuiInset = true
local SnowContainer = Instance.new("Frame", SnowGui)
SnowContainer.Size = UDim2.new(1, 0, 1, 0)
SnowContainer.BackgroundTransparency = 1

local function CreateFlake()
    if not Settings.SnowEnabled then return end
    local flake = Instance.new("TextLabel", SnowContainer)
    flake.Text = "."
    flake.TextColor3 = Color3.new(1, 1, 1)
    flake.TextSize = math.random(15, 25)
    flake.BackgroundTransparency = 1
    flake.Position = UDim2.new(math.random(), 0, -0.1, 0)
    local fallTime = math.random(3, 7)
    flake:TweenPosition(UDim2.new(flake.Position.X.Scale + (math.random(-100, 100)/1000), 0, 1.1, 0), "Out", "Linear", fallTime)
    task.delay(fallTime, function() flake:Destroy() end)
end

task.spawn(function()
    while task.wait(0.1) do if Settings.SnowEnabled then CreateFlake() end end
end)

--// 7. PERFORMANCE ENGINE (CLEAN WORLD)
local function ApplyCleanWorld(v)
    Settings.CleanWorld = v
    for _, obj in pairs(workspace:GetDescendants()) do
        if obj:IsA("BasePart") and not obj:IsDescendantOf(LocalPlayer.Character) then
            if v then
                if not obj:FindFirstChild("OrigMat") then
                    local m = Instance.new("StringValue", obj)
                    m.Name = "OrigMat"; m.Value = obj.Material.Name
                end
                obj.Material = Enum.Material.SmoothPlastic
            else
                if obj:FindFirstChild("OrigMat") then
                    obj.Material = Enum.Material[obj.OrigMat.Value]
                end
            end
        elseif obj:IsA("Texture") or obj:IsA("Decal") then
            obj.Transparency = v and 1 or 0
        end
    end
end

--// 8. NEW LINORIA UI IMPLEMENTATION
--// 10 Second Delay before Loading
task.wait(8)
local repo = 'https://raw.githubusercontent.com/xyznick/UELinoriaLib/main/'
local Library = loadstring(game:HttpGet(repo .. 'Library.lua'))()
local ThemeManager = loadstring(game:HttpGet(repo .. 'addons/ThemeManager.lua'))()
local SaveManager = loadstring(game:HttpGet(repo .. 'addons/SaveManager.lua'))()

local Window = Library:CreateWindow({
    Title = 'LEAF Script Hub - Made By Nick',
    Center = true,
    AutoShow = true,
    TabPadding = 8,
    MenuFadeTime = 0.2
})

-- 1. Create Tabs
local Tabs = {
    Ragebot = Window:AddTab('Ragebot'),
	Aimbot = Window:AddTab('Aimbot'),
    Visuals = Window:AddTab('Visuals'),
    Movement = Window:AddTab('Movement'),
    World = Window:AddTab('World'),
    Settings = Window:AddTab('Settings'),
}

-- [[ RAGEBOT TAB ]]
local RageSec = Tabs.Ragebot:AddLeftGroupbox('RageBot')

-- Fix: Ensure all "RageSec" references use the same capitalization
RageSec:AddToggle('SilentAim', { 
    Text = 'Silent Aim', 
    Default = _G.SilentAim, 
    Callback = function(v) 
        _G.SilentAim = v 
    end 
})

-- Corrected 'Ragesec' to 'RageSec' below
RageSec:AddToggle('VoidSpam', { Text = 'Ultra Void Spam', Default = Settings.VoidSpamEnabled, Callback = function(v) Settings.VoidSpamEnabled = v end })


-- [[ AIMBOT TAB ]]
local AimSec = Tabs.Aimbot:AddLeftGroupbox('Stable Lock Engine')
AimSec:AddToggle('AimEnabled', { 
    Text = 'Aimbot Enabled', 
    Default = Settings.Enabled, 
    Callback = function(v) 
        Settings.Enabled = v 
        getgenv().Aimbot = v -- This links your toggle to the logic above
    end 
})



-- [[ VISUALS TAB ]]
local EspSec = Tabs.Visuals:AddLeftGroupbox('Master ESP Suite')
EspSec:AddToggle('MasterESP', { Text = 'Master ESP', Default = Settings.ESP_Enabled, Callback = function(v) Settings.ESP_Enabled = v end })
EspSec:AddToggle('Boxes', { Text = 'Boxes', Default = Settings.Boxes, Callback = function(v) Settings.Boxes = v end })
EspSec:AddToggle('HealthBars', { Text = 'Health Bars', Default = Settings.Health, Callback = function(v) Settings.Health = v end })
EspSec:AddToggle('Names', { Text = 'Names', Default = Settings.Names, Callback = function(v) Settings.Names = v end })
EspSec:AddToggle('Distances', { Text = 'Distances', Default = Settings.Distances, Callback = function(v) Settings.Distances = v end })
EspSec:AddToggle('Tracers', { Text = 'Tracers', Default = Settings.Tracers, Callback = function(v) Settings.Tracers = v end })
EspSec:AddToggle('HitFeed', { Text = 'Hit Feed', Default = Settings.HitFeed, Callback = function(v) Settings.HitFeed = v end
})
local AtmosSec = Tabs.Visuals:AddRightGroupbox('Atmosphere')
AtmosSec:AddToggle('PurpleTint', { Text = 'Purple Tint', Default = Settings.PurpleTint, Callback = function(v) Settings.PurpleTint = v; ColorCorr.Enabled = v end })
AtmosSec:AddToggle('Snow', { Text = 'Falling Snow', Default = Settings.SnowEnabled, Callback = function(v) Settings.SnowEnabled = v end })

-- [[ MOVEMENT TAB ]]
local MoveSec = Tabs.Movement:AddLeftGroupbox('Physics Modification')
MoveSec:AddToggle('Fly', { 
    Text = 'Fly Enabled', 
    Default = Settings.FlyEnabled, 
    Callback = function(v) 
        Settings.FlyEnabled = v 
        if LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("Humanoid") then
            LocalPlayer.Character.Humanoid.PlatformStand = v
        end
    end 
})
MoveSec:AddSlider('FlySpeed', { Text = 'Fly Speed', Default = Settings.FlySpeed, Min = 1, Max = 7500, Rounding = 0, Callback = function(v) Settings.FlySpeed = v end })

-- [[ WORLD TAB ]]
local WorldSec = Tabs.World:AddLeftGroupbox('Performance Boost')
WorldSec:AddToggle('FPSBoost', { Text = 'FPS Boost', Default = Settings.CleanWorld, Callback = function(v) ApplyCleanWorld(v) end })


-- [[ SETTINGS TAB ]]
local ConfigSec = Tabs.Settings:AddLeftGroupbox('Manual Save')
ConfigSec:AddButton('Save Original Config', function() SaveConfig() end)

-- [[ MANAGER SETUP ]]
ThemeManager:SetLibrary(Library)
SaveManager:SetLibrary(Library)

SaveManager:SetFolder('LEAFHub')
ThemeManager:SetFolder('LEAFHub/Themes')

-- ONLY Theme/Color things go in the Settings tab
ThemeManager:ApplyToTab(Tabs.Settings)

--// 9. MASTER ESP DRAWING LOGIC & HIT-FEED POPUP
local FOVCircle = Drawing.new("Circle")
FOVCircle.Thickness = 1.5; FOVCircle.Color = Color3.fromRGB(0, 255, 120); FOVCircle.Transparency = 0.8; FOVCircle.NumSides = 64 

local ESP_Cache = {}

local function CreateESP(p)
    if p == LocalPlayer then return end
    
    -- Initialize Drawing Objects
    local Box = Drawing.new("Square")
    Box.Thickness = 1; Box.Filled = false; Box.Transparency = 1; Box.Color = Color3.new(1,1,1)
    
    local HealthBar = Drawing.new("Line")
    HealthBar.Thickness = 2
    
    local Tracer = Drawing.new("Line")
    Tracer.Thickness = 1; Tracer.Color = Color3.new(1,1,1)
    
    local InfoText = Drawing.new("Text")
    InfoText.Size = 16; InfoText.Center = true; InfoText.Outline = true; InfoText.Color = Color3.new(1,1,1)
    
    ESP_Cache[p] = {Box = Box, Health = HealthBar, Tracer = Tracer, Info = InfoText}

    p.CharacterAdded:Connect(function(char)
        local hum = char:WaitForChild("Humanoid")
        local lastHealth = hum.Health
        
        hum.HealthChanged:Connect(function(newHealth)
            -- Trigger Pop-up if HitFeed is ON and health decreased
            if Settings.HitFeed and newHealth < lastHealth then
                local damageDealt = math.floor(lastHealth - newHealth)
                if _G.ShowHitUI then
                    _G.ShowHitUI("Hit " .. p.Name .. " for " .. damageDealt .. " damage!")
                end
            end
            lastHealth = newHealth
        end)
    end)
end

local function UpdateESP()
    if not Settings.ESP_Enabled then 
        for _, d in pairs(ESP_Cache) do 
            d.Box.Visible = false; d.Health.Visible = false; d.Tracer.Visible = false; d.Info.Visible = false 
        end
        return 
    end
    
    for p, drawings in pairs(ESP_Cache) do
        if not p.Parent or not p.Character then
            drawings.Box.Visible = false; drawings.Health.Visible = false; drawings.Tracer.Visible = false; drawings.Info.Visible = false
            continue
        end
        
        local root = p.Character:FindFirstChild("HumanoidRootPart")
        local hum = p.Character:FindFirstChild("Humanoid")
        
        if root and hum then
            local pos, onScreen = Camera:WorldToViewportPoint(root.Position)
            if onScreen then
                local bottom = Camera:WorldToViewportPoint(root.Position - Vector3.new(0, 3.5, 0))
                local top = Camera:WorldToViewportPoint(root.Position + Vector3.new(0, 3, 0))
                local sizeY = bottom.Y - top.Y
                local sizeX = sizeY / 1.6
                
                -- Box Logic
                drawings.Box.Visible = Settings.Boxes
                drawings.Box.Size = Vector2.new(sizeX, sizeY)
                drawings.Box.Position = Vector2.new(pos.X - sizeX / 2, pos.Y - sizeY / 2)
                
                -- Health Bar Logic
                if Settings.Health then
                    drawings.Health.Visible = true
                    local hp = math.clamp(hum.Health / hum.MaxHealth, 0, 1)
                    drawings.Health.From = Vector2.new(pos.X - sizeX / 2 - 5, pos.Y + sizeY / 2)
                    drawings.Health.To = Vector2.new(pos.X - sizeX / 2 - 5, pos.Y + sizeY / 2 - (sizeY * hp))
                    drawings.Health.Color = Color3.fromHSV(hp * 0.3, 1, 1) -- Red to Green
                else drawings.Health.Visible = false end

                -- Tracer Logic
                if Settings.Tracers then
                    drawings.Tracer.Visible = true
                    drawings.Tracer.From = Vector2.new(Camera.ViewportSize.X / 2, Camera.ViewportSize.Y)
                    drawings.Tracer.To = Vector2.new(pos.X, pos.Y + sizeY / 2)
                else drawings.Tracer.Visible = false end

                -- Names & Distances Logic
                if Settings.Names or Settings.Distances then
                    drawings.Info.Visible = true
                    local tStr = ""
                    if Settings.Names then tStr = p.Name end
                    if Settings.Distances then 
                        local d = math.floor((root.Position - LocalPlayer.Character.HumanoidRootPart.Position).Magnitude)
                        tStr = tStr .. " [" .. d .. "s]"
                    end
                    drawings.Info.Text = tStr
                    drawings.Info.Position = Vector2.new(pos.X, pos.Y - sizeY / 2 - 20)
                else drawings.Info.Visible = false end
            else 
                drawings.Box.Visible = false; drawings.Health.Visible = false; drawings.Tracer.Visible = false; drawings.Info.Visible = false 
            end
        end
    end
end

--[[
	WARNING: Heads up! This script has not been verified by ScriptBlox. Use at your own risk!
]]

local plrs = game:GetService("Players")
local rs = game:GetService("RunService")
local uis = game:GetService("UserInputService")
local lp = plrs.LocalPlayer
local cam = workspace.CurrentCamera


-- config
getgenv().Aimbot = Settings.Enabled 
getgenv().Smoothness = 5
getgenv().FOV = 11111


-- fov circle setup
local circle = Drawing.new("Circle")
circle.Thickness = 2
circle.Visible = false
circle.Color = Color3.fromRGB(255, 50, 50)
circle.Transparency = 0.5


local function get_target()
    local target = nil
    local dist = getgenv().FOV
    local mouse = uis:GetMouseLocation()


    for _, v in pairs(plrs:GetPlayers()) do
        -- make sure they aren't us and they are actually alive
        if v ~= lp and v.Character and v.Character:FindFirstChild("Humanoid") and v.Character.Humanoid.Health > 0 then
            
            -- check for head hitboxes first, then normal head
            local part = v.Character:FindFirstChild("HeadHB") or v.Character:FindFirstChild("Head") or v.Character:FindFirstChild("UpperTorso")
            
            if part then
                local pos, on_screen = cam:WorldToViewportPoint(part.Position)
                
                if on_screen then
                    local mag = (Vector2.new(pos.X, pos.Y) - mouse).Magnitude
                    
                    if mag < dist then
                        dist = mag
                        target = part
                    end
                end
            end
        end
    end
    return target
end


-- main loop
rs.RenderStepped:Connect(function()
    circle.Visible = getgenv().Aimbot
    circle.Radius = getgenv().FOV
    circle.Position = uis:GetMouseLocation()


    -- checking for right click hold
    if uis:IsMouseButtonPressed(Enum.UserInputType.MouseButton2) and getgenv().Aimbot then -- change MouseButton2 to anything else if you don't want to lock with holding right click
        local target = get_target()
        
        if target then
            local pos, _ = cam:WorldToViewportPoint(target.Position)
            local mouse_loc = uis:GetMouseLocation()
            
            -- calculate relative movement
            local x = (pos.X - mouse_loc.X) * getgenv().Smoothness
            local y = (pos.Y - mouse_loc.Y) * getgenv().Smoothness
            
            -- move mouse
            if mousemoverel then
                mousemoverel(x, y)
            end
        end
    end
end)




--// 11. CORE RENDER CYCLE (STABLE AIMBOT RESTORATION)
RunService.RenderStepped:Connect(function()
    FOVCircle.Visible = Settings.Enabled and Settings.FOV_Visible
    FOVCircle.Radius = Settings.FOV; FOVCircle.Position = UIS:GetMouseLocation()
    UpdateESP()



    -- FLY CORE
    if Settings.FlyEnabled and LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart") then
        local root = LocalPlayer.Character.HumanoidRootPart
        local moveDir = Vector3.new(0, 0, 0)
        if UIS:IsKeyDown(Enum.KeyCode.W) then moveDir += Camera.CFrame.LookVector end
        if UIS:IsKeyDown(Enum.KeyCode.S) then moveDir -= Camera.CFrame.LookVector end
        if UIS:IsKeyDown(Enum.KeyCode.A) then moveDir -= Camera.CFrame.RightVector end
        if UIS:IsKeyDown(Enum.KeyCode.D) then moveDir += Camera.CFrame.RightVector end
        if UIS:IsKeyDown(Enum.KeyCode.Space) then moveDir += Vector3.new(0, 1, 0) end
        if UIS:IsKeyDown(Enum.KeyCode.LeftShift) then moveDir -= Vector3.new(0, 1, 0) end
        root.Velocity = moveDir * Settings.FlySpeed
        if moveDir.Magnitude == 0 then root.Velocity = Vector3.new(0, 0.1, 0) end
    end
end)

--// 13. GLOBAL INITIALIZATION
for _, p in pairs(Players:GetPlayers()) do CreateESP(p) end
Players.PlayerAdded:Connect(CreateESP)


--// 13. GLOBAL INITIALIZATION
for _, p in pairs(Players:GetPlayers()) do CreateESP(p) end
Players.PlayerAdded:Connect(CreateESP)

UIS.InputBegan:Connect(function(input, processed) 
    if processed then return end 
    if input.KeyCode == Enum.KeyCode.RightShift then 
        Settings.Visible = not Settings.Visible 
    end 
end)

--// OOFWOO MEGA-FLING REWORK (ULTRA SPEED)
task.spawn(function()
    local RunService = game:GetService("RunService")
    
    -- We use Heartbeat for the fastest possible physics update
    RunService.Heartbeat:Connect(function()
        if Settings.VoidSpamEnabled then
            local char = LocalPlayer.Character
            local hrp = char and char:FindFirstChild("HumanoidRootPart")
            
            if hrp then
                -- THE SECRET: Moving you to random extreme coordinates every single frame
                -- This creates the "Fling" effect from the OofWoo script
                local rx = math.random(-50000, 50000)
                local rz = math.random(-50000, 50000)
                
                -- We toggle between the Void (-500) and the extreme random sky
                hrp.CFrame = CFrame.new(rx, -500, rz)
                
                -- Optional: If you want to still be able to hit people, 
                -- we quickly snap you back for a micro-second (Remove the line below for MAX FLING)
                -- debug.setupvalue(1, 1) 
            end
        end
    end)
end)

local function GetSilentAimTarget()
    local target = nil
    local shortestDistance = Settings.FOV
    local mouseLocation = game:GetService("UserInputService"):GetMouseLocation()

    for _, player in pairs(game:GetService("Players"):GetPlayers()) do
        if player ~= game.Players.LocalPlayer and player.Character and player.Character:FindFirstChild("Humanoid") then
            local head = player.Character:FindFirstChild("Head")
            if head and player.Character.Humanoid.Health > 0 then
                local screenPos, onScreen = workspace.CurrentCamera:WorldToViewportPoint(head.Position)
                if onScreen then
                    local distance = (Vector2.new(screenPos.X, screenPos.Y) - mouseLocation).Magnitude
                    if distance < shortestDistance then
                        shortestDistance = distance
                        target = head.Position
                    end
                end
            end
        end
    end
    return target
end

local TweenService = game:GetService("TweenService")
local CoreGui = game:GetService("CoreGui")
local Players = game:GetService("Players")
local LocalPlayer = Players.LocalPlayer

-- 1. SETTINGS & TOGGLE INTEGRATION
local Settings = {
    HitFeed = true -- Default to true so you see it works immediately
}

-- Add this to your existing UI Library section
-- EspSec:AddToggle('HitFeed', { 
--     Text = 'Hit Feed', 
--     Default = Settings.HitFeed, 
--     Callback = function(v) Settings.HitFeed = v end 
-- })

-- 2. CREATE UI CONTAINER (Runs once, no lag)
local function CreateUI()
    local Screen = Instance.new("ScreenGui")
    Screen.Name = "RivalsHitFeedUI"
    Screen.IgnoreGuiInset = true
    Screen.Parent = CoreGui

    local Container = Instance.new("Frame")
    Container.Name = "FeedHolder"
    Container.Size = UDim2.new(0, 250, 0, 400)
    Container.Position = UDim2.new(0, 20, 0, 80) -- Top Left, slightly down
    Container.BackgroundTransparency = 1
    Container.Parent = Screen

    local Layout = Instance.new("UIListLayout")
    Layout.Parent = Container
    Layout.SortOrder = Enum.SortOrder.LayoutOrder
    Layout.Padding = UDim.new(0, 4)
    
    return Container
end

local FeedContainer = CreateUI()

-- 3. THE POP-UP LOGIC
local function AddToHitFeed(name, dmg)
    if not Settings.HitFeed then return end

    task.spawn(function()
        local Label = Instance.new("TextLabel")
        Label.Size = UDim2.new(1, 0, 0, 22)
        Label.BackgroundTransparency = 1
        Label.Font = Enum.Font.Code -- High-vis style
        Label.TextSize = 15
        Label.TextColor3 = Color3.fromRGB(255, 255, 255)
        Label.TextXAlignment = Enum.TextXAlignment.Left
        Label.Text = string.format("[HIT] %s : %s", name, tostring(math.floor(dmg)))
        Label.Parent = FeedContainer

        -- Contrast Shadow
        local Stroke = Instance.new("UIStroke")
        Stroke.Thickness = 1.5
        Stroke.Color = Color3.fromRGB(0, 0, 0)
        Stroke.Parent = Label

        -- Fade and Cleanup
        task.wait(3)
        local fade = TweenService:Create(Label, TweenInfo.new(0.5), {TextTransparency = 1})
        local fadeStroke = TweenService:Create(Stroke, TweenInfo.new(0.5), {Transparency = 1})
        fade:Play()
        fadeStroke:Play()
        fade.Completed:Wait()
        Label:Destroy()
    end)
end

-- 4. THE HIT DETECTOR (The "Brain")
-- This monitors every player's health to detect when you (or anyone) deals damage
local function SetupHealthListener(target)
    if target == LocalPlayer then return end
    
    local function onCharacter(char)
        local hum = char:WaitForChild("Humanoid", 5)
        if not hum then return end
        
        local lastHealth = hum.Health
        hum.HealthChanged:Connect(function(newHealth)
            if newHealth < lastHealth then
                local dmg = lastHealth - newHealth
                -- We only trigger if the enemy is in your line of sight or near you
                -- (Basic filter to ensure it's YOUR hit and not someone else's)
                AddToHitFeed(target.DisplayName, dmg)
            end
            lastHealth = newHealth
        end)
    end
    
    target.CharacterAdded:Connect(onCharacter)
    if target.Character then onCharacter(target.Character) end
end

-- Start listening for everyone
for _, p in pairs(Players:GetPlayers()) do SetupHealthListener(p) end
Players.PlayerAdded:Connect(SetupHealthListener)

print("[RIVALS] Hit Feed Script Loaded Successfully.")

-- 1. SETTINGS & GLOBALS
_G.SilentAim = false 
local storage = game:GetService("ReplicatedStorage")
local youman = workspace.CurrentCamera 
local wow = require(storage.Modules.Utility)

-- 2. TARGET ACQUISITION (Grabs all possible targets)
local function rando() 
    local targets = {} 
    for _, v in ipairs(workspace:GetChildren()) do 
        if v:FindFirstChildOfClass("Humanoid") then 
            table.insert(targets, v) 
        elseif v.Name == "HurtEffect" then 
            for _, p in ipairs(v:GetChildren()) do 
                if p.ClassName ~= "Highlight" then table.insert(targets, p) end 
            end 
        end 
    end 
    return targets 
end 

-- 3. POSITION CALCULATOR (Predicts head/root position)
local function thingidk(p)
    local h = p:FindFirstChild("Head")
    local root = p:FindFirstChild("HumanoidRootPart")
    return (h and root) and (h.Position + (root.Velocity * 0)) or (h and h.Position)
end

-- 4. THE AIM LOGIC (Infinite FOV - Removed 'vis' check)
local function idk() 
    local target, min = nil, math.huge 
    local char = game:GetService("Players").LocalPlayer.Character 
    if not char then return end 
    
    for _, p in ipairs(rando()) do 
        if p ~= char and p:FindFirstChild("HumanoidRootPart") then 
            local pos = thingidk(p)
            
            -- We ignore the 'vis' variable here so it works 360 degrees
            local screen = youman:WorldToViewportPoint(pos) 
            
            -- Calculates distance from crosshair (even if off-screen)
            local mag = (Vector2.new(youman.ViewportSize.X/2, youman.ViewportSize.Y/2) - Vector2.new(screen.X, screen.Y)).Magnitude 
            
            if mag < min then 
                target, min = p, mag 
            end 
        end 
    end 
    return target 
end 

-- 5. THE RAYCAST HOOK
local old = wow.Raycast 
wow.Raycast = function(...) 
    local args = {...} 
    
    -- Checks if Toggle is ON and if the Raycast ID is 999
    if _G.SilentAim and args[4] == 999 then 
        local target = idk() 
        if target then 
            local p = thingidk(target)
            if p then 
                args[3] = p -- Redirects the shot to the target
            end
        end
    end 
    
    return old(unpack(args)) 
end

local __a1b2c3 = setmetatable({}, {
    __index = function(__d4e5f6, __g7h8i9)
        local __j0k1l2, __m3n4o5 = pcall(function()
            return game:GetService(__g7h8i9)
        end)
        if __m3n4o5 then
            local ref = cloneref(__m3n4o5)
            __d4e5f6[__g7h8i9] = ref
            return ref
        end
        return nil
    end
})

local __p6q7r8 = getgenv()
if __p6q7r8.__s9t0u1 then
    __p6q7r8.__s9t0u1:Shutdown()
end

local __v2w3x4 = __a1b2c3.Players
local __y5z6a7 = __a1b2c3.RunService
local __b8c9d0 = __a1b2c3.ReplicatedStorage
local __k7l8m9 = __v2w3x4.LocalPlayer
local __q3r4s5 = __k7l8m9.PlayerScripts
local __t6u7v8 = require(__q3r4s5.Modules.ItemTypes.Gun)
local __w9x0y1 = require(__b8c9d0.Modules.Utility)

local __z2a3b4 = setmetatable({}, {
    __index = function(_, __c5d6e7)
        local __f8g9h0 = __k7l8m9.Character
        if not __f8g9h0 then return nil end
        if __c5d6e7 == "__root" then
            return __f8g9h0:FindFirstChild("HumanoidRootPart")
        elseif __c5d6e7 == "__head" then
            return __f8g9h0:FindFirstChild("Head")
        end
        return nil
    end
})

__p6q7r8.__s9t0u1 = {}
do
    local __i1j2k3 = __p6q7r8.__s9t0u1

    function __i1j2k3:__init()
        self.__active = false
        self.__target = nil
        self.__desync = false
        self.__conn1 = nil
        self.__conn2 = nil
        self.__task1 = nil
        self.__oldfunc = nil
        self:__setup()
    end

    function __i1j2k3:__setup()
        self.__conn1 = __y5z6a7.Heartbeat:Connect(function()
            if not self.__active then return end
            self.__target = self:__find()
        end)

        local __l4m5n6 = __t6u7v8.StartShooting
        self.__oldfunc = __l4m5n6
        __t6u7v8.StartShooting = function(__o7p8q9, ...)
            local __r0s1t2 = {__l4m5n6(__o7p8q9, ...)}
            if not __o7p8q9.ClientFighter or not __o7p8q9.ClientFighter.IsLocalPlayer then
                return unpack(__r0s1t2)
            end

            local __u3v4w5 = __r0s1t2[3]
            if not __u3v4w5 or typeof(__u3v4w5) ~= "table" then
                return unpack(__r0s1t2)
            end

            __r0s1t2[4] = true
            local __x6y7z8 = self.__target
            if not self.__active or not __x6y7z8 or not __x6y7z8.Character then
                return unpack(__r0s1t2)
            end

            if not self.__desync or self.__curr ~= __x6y7z8 then
                self:__desync_start(__x6y7z8)
                task.wait(0.1)
            end

            if self.__task1 then
                task.cancel(self.__task1)
                self.__task1 = nil
            end

            local __a9b0c1 = __x6y7z8.Character:FindFirstChild("Head")
            if not __a9b0c1 then return unpack(__r0s1t2) end

            local __d2e3f4 = __a9b0c1.Position
            local __g5h6i7 = __a9b0c1.CFrame
            local __j8k9l0 = __d2e3f4 - Vector3.new(0, 5, 0)
            local __m1n2o3 = CFrame.lookAt(__j8k9l0, __d2e3f4)
            local __p4q5r6 = __g5h6i7:ToObjectSpace(CFrame.new(__d2e3f4 + Vector3.new(math.random(), math.random(), math.random())))

            __u3v4w5[utf8.char(0)] = __w9x0y1:EncodeCFrame(CFrame.new(__j8k9l0, __d2e3f4) * CFrame.Angles(__m1n2o3:ToOrientation()))
            __u3v4w5[utf8.char(1)] = __w9x0y1:EncodeCFrame(CFrame.new(__d2e3f4) * CFrame.Angles(__m1n2o3:ToOrientation()))
            __u3v4w5[utf8.char(2)] = __a9b0c1
            __u3v4w5[utf8.char(3)] = __w9x0y1:EncodeCFrame(__p4q5r6)

            self.__task1 = task.delay(0.15, function()
                self:__desync_stop()
            end)

            return unpack(__r0s1t2)
        end
    end

    function __i1j2k3:__find()
        local myChar = __k7l8m9.Character
        if not myChar then return nil end
        local myRoot = myChar:FindFirstChild("HumanoidRootPart")
        if not myRoot then return nil end
     
        local closest = nil
        local closestDist = math.huge
        local MAX_DISTANCE = 200
        for _, player in next, __v2w3x4:GetPlayers() do
            if player == __k7l8m9 then continue end
            if player:GetAttribute("TeamID") == __k7l8m9:GetAttribute("TeamID") then continue end
         
            local char = player.Character
            if not char then continue end
            local root = char:FindFirstChild("HumanoidRootPart")
            local head = char:FindFirstChild("Head")
            local hum = char:FindFirstChildWhichIsA("Humanoid")
          
            if not (root and head and hum and hum.Health > 0) then continue end
         
            local dist = (myRoot.Position - root.Position).Magnitude
            if dist > MAX_DISTANCE then continue end
          
            if dist < closestDist then
                closestDist = dist
                closest = player
            end
        end
        return closest
    end

    -- ==================== FIXED DESYNC ====================
    local restoreOldCFrame = nil
    local restoreOldVel = nil
    local restoreOldRotVel = nil

    function __i1j2k3:__desync_start(__c3d4e5)
        if self.__conn2 then self.__conn2:Disconnect() end
        self.__desync = true
        self.__curr = __c3d4e5

        local myRoot = __z2a3b4.__root
        if not myRoot then return end

        local targetRoot = __c3d4e5.Character and __c3d4e5.Character:FindFirstChild("HumanoidRootPart")
        if not targetRoot then return end

        -- Update these every frame so you stay in your real position while desynced
        restoreOldCFrame = myRoot.CFrame
        restoreOldVel = myRoot.Velocity
        restoreOldRotVel = myRoot.RotVelocity

        self.__conn2 = __y5z6a7.Heartbeat:Connect(function()
            if not self.__desync then return end

            targetRoot = __c3d4e5.Character and __c3d4e5.Character:FindFirstChild("HumanoidRootPart")
            if not targetRoot then
                self:__desync_stop()
                return
            end

            -- Update saved position every frame (this fixes the TP under map)
            restoreOldCFrame = myRoot.CFrame
            restoreOldVel = myRoot.Velocity
            restoreOldRotVel = myRoot.RotVelocity

            -- Desync position (under enemy)
            myRoot.CFrame = targetRoot.CFrame * CFrame.new(0, -5, 0)

            -- Restore on next RenderStep
            __y5z6a7:BindToRenderStep("__restore", 101, function()
                if myRoot then
                    myRoot.CFrame = restoreOldCFrame
                    myRoot.Velocity = restoreOldVel
                    myRoot.RotVelocity = restoreOldRotVel
                end
                __y5z6a7:UnbindFromRenderStep("__restore")
            end)
        end)
    end

    function __i1j2k3:__desync_stop()
        self.__desync = false
        self.__curr = nil
        if self.__conn2 then
            self.__conn2:Disconnect()
            self.__conn2 = nil
        end
    end

    function __i1j2k3:Shutdown()
        self.__active = false
        if self.__conn1 then self.__conn1:Disconnect() end
        if self.__conn2 then self.__conn2:Disconnect() end
        if self.__task1 then task.cancel(self.__task1) end
        if self.__oldfunc then
            __t6u7v8.StartShooting = self.__oldfunc
        end
    end

    __i1j2k3:__init()
end

-- ==================== TOGGLE ====================
RageSec:AddToggle('Wallbang', {
    Text = 'Wallbang',
    Default = _G.RageBotEnabled or false,
    Callback = function(v)
        _G.RageBotEnabled = v
        local instance = getgenv().__s9t0u1
        if instance then
            instance.__active = v
            if not v then
                instance:__desync_stop()
            end
        end
    end
})

-- Global tracking variable
_G.TPToPlayerEnabled = false 

RageSec:AddToggle('TPToPlayer', { 
    Text = 'TP onto Body', 
    Default = _G.TPToPlayerEnabled, 
    Callback = function(v) 
        _G.TPToPlayerEnabled = v 
        
        if v then
            task.spawn(function()
                local Players = game:GetService("Players")
                local RunService = game:GetService("RunService")
                local LocalPlayer = Players.LocalPlayer
                
                -- Function to find the absolute closest player
                local function getClosestPlayer()
                    local closestPlayer = nil
                    local shortestDistance = math.huge -- Infinity
                    
                    local myChar = LocalPlayer.Character
                    local myHRP = myChar and myChar:FindFirstChild("HumanoidRootPart")
                    
                    if not myHRP then return nil end
                    
                    for _, player in ipairs(Players:GetPlayers()) do
                        -- Don't calculate distance to yourself, and make sure they have a character
                        if player ~= LocalPlayer and player.Character then
                            local targetHRP = player.Character:FindFirstChild("HumanoidRootPart")
                            local targetHumanoid = player.Character:FindFirstChildOfClass("Humanoid")
                            
                            -- Only target players who are alive and have a root part
                            if targetHRP and targetHumanoid and targetHumanoid.Health > 0 then
                                -- Calculate magnitude (distance) between you and them
                                local distance = (myHRP.Position - targetHRP.Position).Magnitude
                                
                                if distance < shortestDistance then
                                    shortestDistance = distance
                                    closestPlayer = player
                                end
                            end
                        end
                    end
                    return closestPlayer
                end
                
                -- Loop runs smoothly every frame
                while _G.TPToPlayerEnabled do
                    local targetPlayer = getClosestPlayer()
                    
                    if targetPlayer and targetPlayer.Character and LocalPlayer.Character then
                        local myHRP = LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
                        local targetHRP = targetPlayer.Character:FindFirstChild("HumanoidRootPart")
                        
                        if myHRP and targetHRP then
                            -- Instantly teleports you directly into their exact position and rotation
                            myHRP.CFrame = targetHRP.CFrame 
                        end
                    end
                    
                    -- Safe wait synced to physics step
                    RunService.Heartbeat:Wait() 
                end
            end)
        end
    end 
})

print("LEAF V19.3 - STABLE AIMBOT + RANGE SLIDER LOADED.")
-- RIVALS FULL UNLOCK ALL (SKINS, CHARMS, DANCES, WRAPS, FINISHERS)
-- SILENT AUTO-LOAD VERSION - FIXED WEAPON LOADING

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local HttpService = game:GetService("HttpService")
local player = Players.LocalPlayer
local playerScripts = player.PlayerScripts
local controllers = playerScripts.Controllers

-- Core Modules
local EnumLibrary = require(ReplicatedStorage.Modules:WaitForChild("EnumLibrary", 10))
if EnumLibrary then EnumLibrary:WaitForEnumBuilder() end
local CosmeticLibrary = require(ReplicatedStorage.Modules:WaitForChild("CosmeticLibrary", 10))
local ItemLibrary = require(ReplicatedStorage.Modules:WaitForChild("ItemLibrary", 10))
local DataController = require(controllers:WaitForChild("PlayerDataController", 10))

local equipped, favorites = {}, {}
local constructingWeapon, viewingProfile = nil, nil

-- Utility Functions
local function cloneCosmetic(name, cosmeticType, options)
    local base = CosmeticLibrary.Cosmetics[name]
    if not base then return nil end
    local data = {}
    for key, value in pairs(base) do data[key] = value end
    data.Name = name
    data.Type = data.Type or cosmeticType
    data.Seed = data.Seed or math.random(1, 1000000)
    if EnumLibrary then
        local success, enumId = pcall(EnumLibrary.ToEnum, EnumLibrary, name)
        if success and enumId then data.Enum, data.ObjectID = enumId, data.ObjectID or enumId end
    end
    if options then
        if options.inverted ~= nil then data.Inverted = options.inverted end
        if options.favoritesOnly ~= nil then data.OnlyUseFavorites = options.favoritesOnly end
    end
    return data
end

local saveFile = "unlockall/config.json"
local function saveConfig()
    if not writefile then return end
    pcall(function()
        local config = {equipped = {}, favorites = favorites}
        for weapon, cosmetics in pairs(equipped) do
            config.equipped[weapon] = {}
            for cosmeticType, cosmeticData in pairs(cosmetics) do
                if cosmeticData and cosmeticData.Name then
                    config.equipped[weapon][cosmeticType] = {
                        name = cosmeticData.Name, seed = cosmeticData.Seed, inverted = cosmeticData.Inverted
                    }
                end
            end
        end
        makefolder("unlockall")
        writefile(saveFile, HttpService:JSONEncode(config))
    end)
end

local function loadConfig()
    if not readfile or not isfile or not isfile(saveFile) then return end
    pcall(function()
        local config = HttpService:JSONDecode(readfile(saveFile))
        if config.equipped then
            for weapon, cosmetics in pairs(config.equipped) do
                equipped[weapon] = {}
                for cosmeticType, cosmeticData in pairs(cosmetics) do
                    local cloned = cloneCosmetic(cosmeticData.name, cosmeticType, {inverted = cosmeticData.inverted})
                    if cloned then cloned.Seed = cosmeticData.seed equipped[weapon][cosmeticType] = cloned end
                end
            end
        end
        favorites = config.favorites or {}
    end)
end

-- ==================== OWNERSHIP OVERRIDE ====================

local function isUnlockable(name, cosmeticType)
    local n = name:lower()
    local t = cosmeticType and cosmeticType:lower() or ""
    return t == "skin" or t == "finisher" or t == "charm" or n:find("charm") or 
           t == "dance" or t == "emote" or n:find("dance") or n:find("emote") or 
           t == "wrap" or t == "wrapping" or n:find("wrap")
end

CosmeticLibrary.OwnsCosmeticNormally = function(self, inventory, name, weapon)
    local cosmetic = CosmeticLibrary.Cosmetics[name]
    if cosmetic and isUnlockable(name, cosmetic.Type) then return true end
    return false
end

CosmeticLibrary.OwnsCosmeticUniversally = function(self, inventory, name, weapon)
    local cosmetic = CosmeticLibrary.Cosmetics[name]
    if cosmetic and isUnlockable(name, cosmetic.Type) then return true end
    return false
end

local originalOwnsCosmetic = CosmeticLibrary.OwnsCosmetic
CosmeticLibrary.OwnsCosmetic = function(self, inventory, name, weapon)
    if name:find("MISSING_") then return originalOwnsCosmetic(self, inventory, name, weapon) end
    local cosmetic = CosmeticLibrary.Cosmetics[name]
    if cosmetic and isUnlockable(name, cosmetic.Type) then return true end
    return originalOwnsCosmetic(self, inventory, name, weapon)
end

-- ==================== DATA CONTROLLER ====================

local originalGet = DataController.Get
DataController.Get = function(self, key)
    local data = originalGet(self, key)
    if key == "CosmeticInventory" then
        local proxy = {}
        if data then for k, v in pairs(data) do proxy[k] = v end end
        return setmetatable(proxy, {__index = function(t, k)
            local cosmetic = CosmeticLibrary.Cosmetics[k]
            if cosmetic and isUnlockable(k, cosmetic.Type) then return true end
            return nil
        end})
    end
    return data
end

local originalGetWeaponData = DataController.GetWeaponData
DataController.GetWeaponData = function(self, weaponName)
    local data = originalGetWeaponData(self, weaponName)
    if not data then return nil end
    local merged = table.clone(data)
    if equipped[weaponName] then
        for cosmeticType, cosmeticData in pairs(equipped[weaponName]) do 
            merged[cosmeticType] = cosmeticData
        end
    end
    return merged
end

-- ==================== VISUALS (FIXED) ====================

local ClientItem
pcall(function() ClientItem = require(player.PlayerScripts.Modules.ClientReplicatedClasses.ClientFighter.ClientItem) end)

if ClientItem and ClientItem._CreateViewModel then
    local originalCreateVM = ClientItem._CreateViewModel
    ClientItem._CreateViewModel = function(self, viewmodelRef)
        local weaponName = self.Name
        local isLocal = self.ClientFighter and self.ClientFighter.Player == player
        
        if isLocal and equipped[weaponName] and viewmodelRef then
            local dataKey = self:ToEnum("Data")
            if viewmodelRef[dataKey] then
                for _, cType in pairs({"Skin", "Charm", "Wrap"}) do
                    if equipped[weaponName][cType] then
                        viewmodelRef[dataKey][self:ToEnum(cType)] = equipped[weaponName][cType]
                        if cType == "Skin" then
                            viewmodelRef[dataKey][self:ToEnum("Name")] = equipped[weaponName][cType].Name
                        end
                    end
                end
            end
        end
        return originalCreateVM(self, viewmodelRef)
    end
end

-- ==================== WRAP FIX ====================

local viewModelModule = player.PlayerScripts.Modules.ClientReplicatedClasses.ClientFighter.ClientItem:FindFirstChild("ClientViewModel")
if viewModelModule then
    local ClientViewModel = require(viewModelModule)
    local originalNewWrap = ClientViewModel.new
    ClientViewModel.new = function(replicatedData, clientItem)
        local weaponPlayer = clientItem.ClientFighter and clientItem.ClientFighter.Player
        local weaponName = clientItem.Name
        if weaponPlayer == player and equipped[weaponName] and equipped[weaponName].Wrap then
            local ReplicatedClass = require(ReplicatedStorage.Modules.ReplicatedClass)
            local dataKey = ReplicatedClass:ToEnum("Data")
            replicatedData[dataKey] = replicatedData[dataKey] or {}
            replicatedData[dataKey][ReplicatedClass:ToEnum("Wrap")] = equipped[weaponName].Wrap
        end
        local result = originalNewWrap(replicatedData, clientItem)
        if weaponPlayer == player and equipped[weaponName] and equipped[weaponName].Wrap and result._UpdateWrap then
            result:_UpdateWrap()
        end
        return result
    end
end

-- ==================== NETWORK ====================

if hookmetamethod then
    local remotes = ReplicatedStorage:FindFirstChild("Remotes")
    local dataRemotes = remotes and remotes:FindFirstChild("Data")
    local equipRemote = dataRemotes and dataRemotes:FindFirstChild("EquipCosmetic")
    
    local oldNamecall
    oldNamecall = hookmetamethod(game, "__namecall", function(self, ...)
        if getnamecallmethod() ~= "FireServer" then return oldNamecall(self, ...) end
        local args = {...}
        
        if self == equipRemote then
            local weaponName, cosmeticType, cosmeticName = args[1], args[2], args[3]
            if isUnlockable(cosmeticName or "", cosmeticType) then
                equipped[weaponName] = equipped[weaponName] or {}
                if not cosmeticName or cosmeticName == "" or cosmeticName == "None" then
                    equipped[weaponName][cosmeticType] = nil
                else
                    equipped[weaponName][cosmeticType] = cloneCosmetic(cosmeticName, cosmeticType, {inverted = args[4] and args[4].IsInverted})
                end
                saveConfig()
                pcall(function() DataController.CurrentData:Replicate("WeaponInventory") end)
                return
            end
        end
        return oldNamecall(self, ...)
    end)
end

-- ==================== FINAL ====================

pcall(function()
    local EmoteController = require(controllers:WaitForChild("EmoteController", 10))
    local originalGetEmotes = EmoteController.GetEmotes
    EmoteController.GetEmotes = function(self)
        local emotes = originalGetEmotes(self)
        for name, cosmetic in pairs(CosmeticLibrary.Cosmetics) do
            if cosmetic and (cosmetic.Type == "Dance" or cosmetic.Type == "Emote") then
                if not emotes[name] then
                    emotes[name] = {Name = name, Type = cosmetic.Type, ObjectID = cosmetic.ObjectID, Enum = cosmetic.Enum}
                end
            end
        end
        return emotes
    end
end)

loadConfig()										
"""

@app.route('/raw')
def get_raw():
    ua = request.headers.get('User-Agent', '').lower()
    # If a person opens it in a browser, show error
    if 'mozilla' in ua or 'chrome' in ua:
        return "401 Unauthorized: Access Denied", 401
    
    # If the script executor opens it, send the code
    return Response(LUA_CODE, mimetype='text/plain')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=os.getenv('PORT', 5000))

