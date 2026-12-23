using System.Collections.Generic;
using UnityEngine;
using P = PixelPalette;
using K = BuildingKit;

/// <summary>
/// Information Age buildings in pixel art: dark glass and brushed steel, neon cyan lines, satellite
/// dishes and server racks, with holograms and nanotech for the cyber layer.
/// </summary>
public static partial class PlaceholderArt
{
    private static readonly Dictionary<string, (PixelDrawer draw, int frames, float fps)> InformationBuildingArt =
        new Dictionary<string, (PixelDrawer, int, float)>
        {
            { "SmartTower", (PxSmartTower, 4, 3f) }, { "DataBank", (PxDataBank, 4, 6f) }, { "SpecOpsBase", (PxSpecOpsBase, 4, 4f) },
            { "PlasmaRange", (PxPlasmaRange, 4, 6f) }, { "DroneHangar", (PxDroneHangar, 4, 6f) }, { "NanoClinic", (PxNanoClinic, 4, 4f) },
            { "PlasmaTurret", (PxPlasmaTurret, 4, 8f) }, { "OrbitalUplink", (PxOrbitalUplink, 4, 4f) }, { "MissileBattery", (PxMissileBattery, 4, 4f) },
            { "Nanoforge", (PxNanoforge, 4, 6f) }, { "Nanoassembler", (PxNanoassembler, 4, 6f) }, { "PlasmaTankWorks", (PxPlasmaTankWorks, 4, 5f) },
            { "AndroidLab", (PxAndroidLab, 4, 5f) }, { "JetHangar", (PxJetHangar, 4, 4f) }, { "FusionReactor", (PxFusionReactor, 4, 6f) },
            { "SiliconQuarry", (PxSiliconQuarry, 4, 5f) }, { "ChipFab", (PxChipFab, 4, 6f) },
        };

    private static readonly Color32[] DarkGlass = { P.Hex("101820"), P.Hex("1c2a36"), P.Hex("2c4252"), P.Hex("4a6a80") };
    private static readonly Color32[] Brushed = { P.Hex("4a5058"), P.Hex("767e88"), P.Hex("a6aeb8"), P.Hex("d4dae0") };

    /// <summary>A block of dark glass with a steel frame and a neon line along it.</summary>
    private static void GlassBlock(K k, int x0, int y0, int x1, int y1, bool lit = true)
    {
        for (int y = y0; y <= y1; y++)
            for (int x = x0; x <= x1; x++)
                k.Px(x, y, (x - x0) % 8 == 0 || (y - y0) % 6 == 0 ? Brushed[1] : ((x + y) % 11 == 0 && lit ? DarkGlass[3] : x < x0 + 2 ? DarkGlass[2] : DarkGlass[1]));
        k.HLine(x0, x1, y1, Brushed[3]);
        k.HLine(x0, x1, y0 + 1, P.Neon[2]);
    }

    private static void Dish(K k, int x, int y, int r)
    {
        k.Ellipse(x, y, r, r * 0.6f, Brushed, l => l.x <= x + 1);
        k.Line(x, y, x + r, y + r / 2, Brushed[2]);
        k.Px(x + r, y + r / 2, P.Red[3]);
    }

    private static void Holo(K k, int x0, int y0, int x1, int y1)
    {
        // a flickering hologram panel
        bool on = k.Frame % 2 == 0;
        for (int y = y0; y <= y1; y++)
            for (int x = x0; x <= x1; x++)
                if ((y + k.Frame) % 2 == 0) k.Px(x, y, on ? new Color32(90, 216, 255, 170) : new Color32(90, 216, 255, 110));
    }

    // ---------- Housing and money ----------

    private static void PxSmartTower(K k)
    {
        // A tall dark-glass tower with lit floors, a rooftop garden and a hologram sign.
        k.Ground(2, 2, 62, 6);
        int floors = 8 + (k.Level >= 1 ? 1 : 0), top = 4 + floors * 7;
        GlassBlock(k, 8, 4, 56, top);
        for (int f = 1; f < floors; f++) for (int i = 0; i < 5; i++) if ((f * 3 + i) % 4 != 0) k.Rect(11 + i * 9, 5 + f * 7, 15 + i * 9, 7 + f * 7, P.Glow[2]);
        k.Rect(6, top, 58, top + 2, Brushed[2]);
        for (int i = 0; i < 5; i++) k.Ellipse(12 + i * 10, top + 4, 3, 2, P.Leaf);
        Holo(k, 20, top + 8, 44, top + 14);
        k.Finish();
    }

    private static void PxDataBank(K k)
    {
        // A black finance hub: walls of server racks blinking behind glass, a dish on the roof.
        k.Rect(2, 2, 62, 4, Brushed[1]);
        GlassBlock(k, 6, 5, 58, 40);
        for (int x = 10; x < 56; x += 6)
            for (int y = 10; y < 36; y += 3)
                k.Px(x, y, (x + y + k.Frame) % 3 == 0 ? P.Ray[2] : (x * y + k.Frame) % 5 == 0 ? P.Red[3] : P.Neon[1]);
        k.Door(28, 5, 8, 9);
        Dish(k, 46, 46, 6);
        for (int i = 0; i < 2 + k.Level; i++) k.HLine(44 + i * 4, 47 + i * 4, 3, P.Gold[2]);
        k.Finish();
    }

    // ---------- Industry ----------

    private static void PxSiliconQuarry(K k)
    {
        // An open pit of pale quartz sand, conveyors and a sorting shed.
        k.Ground(2, 2, 94, 70, P.Sand);
        k.Pit(10, 20, 60, 56);
        for (int i = 0; i < 10; i++) k.Px(16 + k.R(0, 40), 26 + k.R(0, 26), i % 2 == 0 ? P.White : P.Neon[3]);
        k.Line(60, 40, 80, 20, Brushed[1], 3);
        GlassBlock(k, 70, 6, 92, 22);
        for (int i = 0; i < 2 + k.Level; i++) k.Ellipse(14 + i * 9, 8, 4, 3, P.Sand);
        k.Finish();
    }

    private static void PxChipFab(K k)
    {
        // A white clean-room fab: a tall scrubber tower, spinning fans on the roof and a neon circuit on the wall.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Concrete);
        ModernistWall(k, 6, 16, 30, 62); k.Mass(6, 16, 30, 62, 12, Brushed, 8);
        k.Stack(12, 74, 7, 12, Brushed, Turquoise);
        ModernistWall(k, 32, 16, 88, 42); k.Mass(32, 16, 88, 42, 18, Brushed, 0);
        k.Vent(38, 50, Brushed); k.Vent(56, 50, Brushed); k.Vent(74, 50, Brushed);
        for (int x = 38; x < 84; x += 12) { k.HLine(x, x + 7, 31, P.Neon[2]); k.VLine(x + 7, 23, 31, P.Neon[2]); k.Px(x, 31, P.Neon[3]); k.Px(x + 7, 22, P.Neon[3]); }
        for (int y = 28; y < 58; y += 10) { k.Rect(10, y, 25, y + 5, DarkGlass[2]); k.HLine(10, 25, y + 5, P.Water[4]); }
        k.Door(14, 16, 9, 10);
        k.Door(54, 16, 12, 14);
        k.Tank(84, 6, 6, 14, P.Chrome); k.Pipe(78, 12, 70, 12, P.Chrome); k.Pipe(70, 12, 70, 16, P.Chrome);
        k.Px(33 + (k.Frame * 9) % 40, 23, P.White);
        for (int i = 0; i < k.Level; i++) k.Crate(8 + i * 10, 6);
        if (k.Level >= 2) k.Lamp(48, 6, 16, P.Neon[3]);
        if (k.Level >= 3) k.HLine(32, 88, 43, P.Gold[2]);
        k.Finish();
    }

    private static void PxNanoforge(K k)
    {
        // A sleek forge: a glass vat dome on the roof where clouds of nanites knit steel.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 14, Concrete);
        k.Stack(72, 36, 9, 34, Brushed); k.Stack(84, 36, 8, 26, Brushed);
        GlassBlock(k, 6, 14, 68, 42);
        k.Mass(6, 14, 68, 42, 16, Brushed);
        k.Ellipse(37, 53, 22, 4, Brushed);
        for (int y = 54; y < 74; y++) for (int x = 17; x <= 57; x++)
        {
            float u = (x - 37) / 20f, v = (y - 54) / 19f;
            if (u * u + v * v > 1f) continue;
            k.Px(x, y, u * u + v * v > 0.82f ? P.Neon[2] : u < -0.35f && v > 0.35f ? P.Water[4] : DarkGlass[2]);
        }
        for (int i = 0; i < 26; i++) k.Px(23 + (k.R(0, 28) + k.Frame * 3) % 28, 55 + k.R(0, 11), (i + k.Frame) % 3 == 0 ? P.Neon[3] : P.White);
        k.Rect(32, 55, 42, 58, P.Steel[2]); k.HLine(32, 42, 58, P.Steel[3]);
        k.Door(30, 14, 14, 18, open: true); k.Rect(33, 14, 40, 24, P.Neon[k.Frame % 2 == 0 ? 3 : 2]);
        k.Pipe(68, 22, 80, 22, Brushed); k.Pipe(80, 22, 80, 36, Brushed); k.Px(74, 23, P.Neon[3]);
        k.Rails(4, 92, 5);
        for (int i = 0; i < 2 + k.Level; i++) { int x = 72 + (i % 2) * 10, y = 9 + (i / 2) * 3; k.Rect(x, y, x + 7, y + 2, P.Steel[2]); k.HLine(x, x + 7, y + 2, P.White); }
        if (k.Level >= 2) k.Lamp(4, 7, 18, P.Neon[3]);
        if (k.Level >= 3) k.HLine(6, 68, 43, P.Gold[2]);
        k.Finish();
    }

    private static void PxNanoassembler(K k)
    {
        // A long glass plant with a gantry over its roof; finished parts slide out on a conveyor.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Concrete);
        GlassBlock(k, 6, 16, 90, 42);
        k.Mass(6, 16, 90, 42, 18, Brushed);
        k.VLine(14, 50, 76, Brushed[2]); k.VLine(15, 50, 76, Brushed[1]); k.VLine(80, 50, 76, Brushed[2]); k.VLine(81, 50, 76, Brushed[1]);
        k.Rect(12, 74, 84, 77, Brushed[2]); k.HLine(12, 84, 77, Brushed[3]);
        int hx = 26 + Mathf.RoundToInt((Mathf.Sin(k.T * Mathf.PI * 2f) + 1f) * 20f);
        k.Rect(hx - 4, 71, hx + 4, 74, P.Gold[2]); k.VLine(hx, 62, 71, Brushed[3]); k.Px(hx, 61, P.Neon[3]);
        k.Rect(hx - 6, 54, hx + 6, 58, P.Neon[1]); k.HLine(hx - 6, hx + 6, 58, P.Neon[3]);
        k.Rect(30, 16, 62, 34, P.Neon[0]); k.HLine(29, 63, 35, Brushed[3]);
        Holo(k, 33, 19, 59, 31);
        k.Rect(6, 8, 90, 11, Brushed[1]); k.HLine(6, 90, 11, Brushed[3]);
        for (int i = 0; i < 4; i++) k.Crate(8 + ((i * 20 + k.Frame * 4) % 76), 12);
        if (k.Level >= 1) k.Vent(68, 48, Brushed);
        if (k.Level >= 2) k.Vent(22, 48, Brushed);
        if (k.Level >= 3) k.HLine(6, 90, 43, P.Gold[2]);
        k.Finish();
    }

    private static void PxFusionReactor(K k)
    {
        // A ring-shaped tokamak under a tall glass dome, plasma racing round inside it; cooling towers behind.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Concrete);
        foreach (int tx in new[] { 14, 82 })
        {
            for (int y = 30; y <= 70; y++) { int w = 9 - (int)(Mathf.Sin((y - 30) / 40f * Mathf.PI) * 3f); for (int x = tx - w; x <= tx + w; x++) k.Px(x, y, x < tx - w + 3 ? Concrete[3] : x > tx + w - 4 ? Concrete[1] : Concrete[2]); }
            k.Ellipse(tx, 70, 9, 2, Concrete); k.Ellipse(tx, 70, 6, 1, P.Coal);
        }
        for (int y = 26; y <= 70; y++) for (int x = 14; x <= 82; x++)
        {
            float u = (x - 48) / 34f, v = (y - 26) / 44f, d = u * u + v * v;
            if (d > 1f) continue;
            bool rib = (x - 48) % 17 == 0 || (y - 26) % 14 == 0;
            k.Px(x, y, d > 0.92f ? Brushed[2] : rib ? Brushed[1] : u < -0.4f && v > 0.4f ? P.Water[4] : DarkGlass[u < 0 ? 2 : 1]);
        }
        k.Ellipse(48, 40, 25, 11, Brushed); k.Ellipse(48, 41, 17, 6, P.Coal);
        float a = k.T * Mathf.PI * 2f;
        for (int i = 0; i < 12; i++)
        {
            float t = a + i * 0.28f;
            k.Ellipse(48 + Mathf.Cos(t) * 21, 41 + Mathf.Sin(t) * 8, i < 3 ? 2.2f : 1.4f, i < 3 ? 2 : 1.2f, P.Neon);
        }
        for (int x = 24; x <= 72; x += 24) { k.Rect(x - 3, 26, x + 3, 36, Brushed[2]); k.HLine(x - 3, x + 3, 36, Brushed[3]); }
        k.Rect(10, 16, 86, 27, Brushed[1]); k.HLine(10, 86, 27, Brushed[3]); k.Shade(10, 16, 86, 26);
        for (int x = 16; x < 82; x += 8) k.Px(x, 22, (x / 8 + k.Frame) % 3 == 0 ? P.Neon[3] : P.Neon[1]);
        k.Door(42, 16, 12, 9);
        k.Pipe(20, 10, 76, 10, P.Chrome); k.Pipe(20, 10, 20, 16, P.Chrome); k.Pipe(76, 10, 76, 16, P.Chrome);
        if (k.Level >= 1) { k.Lamp(5, 5, 14, P.Neon[3]); k.Lamp(91, 5, 14, P.Neon[3]); }
        if (k.Level >= 3) k.HLine(10, 86, 28, P.Gold[2]);
        k.Finish();
    }

    // ---------- Military ----------

    private static void PxSpecOpsBase(K k)
    {
        // A low black compound with a watch block, a turning radar mast and a marked helipad.
        k.Ground(2, 2, 94, 68, P.Dirt);
        k.Paving(5, 4, 91, 30, Concrete);
        GlassBlock(k, 6, 30, 66, 50); k.Mass(6, 30, 66, 50, 14, Brushed);
        GlassBlock(k, 8, 52, 28, 72); k.Mass(8, 52, 28, 72, 6, Brushed, 0);
        k.Door(32, 30, 10, 13);
        k.VLine(54, 62, 84, Brushed[2]); k.VLine(55, 62, 84, Brushed[1]); k.HLine(49, 60, 80, Brushed[2]);
        float a = k.T * Mathf.PI * 2f;
        k.Line(54, 85, 54 + Mathf.Cos(a) * 9, 85 + Mathf.Sin(a) * 3, P.Neon[2], 2);
        k.Ellipse(76, 22, 16, 10, Concrete); k.Ellipse(76, 22, 12, 7, P.Iron);
        k.VLine(71, 18, 26, P.White); k.VLine(81, 18, 26, P.White); k.HLine(71, 81, 22, P.White);
        for (int i = 0; i < 4; i++) k.Px(60 + (i % 2) * 32, 14 + (i / 2) * 16, (i + k.Frame) % 2 == 0 ? P.Glow[3] : P.Glow[1]);
        Sandbags(k, 8, 50, 6, 2);
        for (int i = 0; i < k.Level + 1; i++) k.Crate(8 + i * 10, 17);
        k.Banner(70, 40, 24);
        k.Finish();
    }

    private static void PxPlasmaRange(K k)
    {
        // A firing gallery facing holographic targets down marked lanes; cyan bolts streak downrange.
        k.Ground(2, 2, 94, 80, P.Dirt);
        k.Paving(6, 10, 90, 56, Brushed);
        GlassBlock(k, 8, 56, 88, 74); k.Mass(8, 56, 88, 74, 14, Brushed);
        k.Stack(14, 80, 7, 9, Brushed, Turquoise); k.Vent(70, 78, Brushed);
        k.Rect(10, 44, 86, 55, Brushed[0]); k.HLine(10, 86, 55, P.Neon[1]);
        int n = 3 + Mathf.Min(k.Level, 1);
        for (int i = 0; i < n; i++) { int x = 12 + i * 22; k.Ellipse(x + 4, 33, 6, 2, Brushed); Holo(k, x, 36, x + 8, 52); k.Ellipse(x + 4, 46, 2.6f, 2.6f, P.Red); }
        for (int i = 0; i <= 4; i++) k.LaneRail(5 + i * 21 + (i == 4 ? 0 : 0), 14, 34, Brushed);
        k.Rect(4, 8, 92, 14, Brushed[1]); k.HLine(4, 92, 14, Brushed[3]); k.HLine(4, 92, 10, P.Neon[2]);
        for (int i = 0; i < 4; i++) { int x = 14 + i * 21; k.Rect(x, 15, x + 7, 17, P.Coal[2]); k.HLine(x + 2, x + 9, 17, Brushed[2]); }
        int f = k.Frame;
        k.Line(20 + f * 6, 18 + f * 5, 24 + f * 6, 22 + f * 5, P.Neon[3], 2);
        k.Line(62 - f * 2, 38 - f * 5, 60 - f * 2, 33 - f * 5, P.Neon[2], 2);
        if (k.Level >= 2) { k.Lamp(2, 16, 22, P.Neon[3]); k.Lamp(94, 16, 22, P.Neon[3]); }
        if (k.Level >= 3) k.HLine(8, 88, 75, P.Gold[2]);
        k.Finish();
    }

    private static void PxDroneHangar(K k)
    {
        // A hangar with a flat landing deck and a control tower; drones lift off and settle.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Concrete);
        GlassBlock(k, 4, 16, 24, 64); k.Mass(4, 16, 24, 64, 8, Brushed, 0);
        k.Rect(2, 56, 26, 64, P.Water[1]); k.HLine(2, 26, 64, P.Water[4]); k.HLine(2, 26, 56, Brushed[3]);
        k.VLine(14, 74, 88, Brushed[2]); k.Px(14, 89, k.Frame % 2 == 0 ? P.Red[3] : P.Red[1]);
        GlassBlock(k, 26, 16, 92, 36); k.Mass(26, 16, 92, 36, 24, Concrete, 0);
        k.Rect(36, 16, 62, 30, P.Coal[1]); k.HLine(35, 63, 31, Brushed[3]); k.Ellipse(49, 22, 8, 2.4f, Brushed); k.Px(49, 23, P.Neon[3]);
        for (int i = 0; i < 2 + Mathf.Min(k.Level, 1); i++)
        {
            int x = 38 + i * 20;
            k.Ellipse(x, 49, 8, 4, P.Neon); k.Ellipse(x, 49, 6, 3, Concrete); k.Px(x, 49, P.Neon[3]);
            int lift = ((k.Frame + i) % 4) * 4;
            k.Ellipse(x, 56 + lift, 5, 2.4f, Brushed); k.Px(x, 55 + lift, P.Neon[3]);
            k.HLine(x - 8, x + 8, 58 + lift, k.Frame % 2 == 0 ? Brushed[3] : Brushed[1]);
        }
        for (int i = 0; i < k.Level; i++) k.Crate(8 + i * 11, 6);
        if (k.Level >= 2) k.Lamp(88, 5, 9, P.Neon[3]);
        if (k.Level >= 3) k.HLine(26, 92, 37, P.Gold[2]);
        k.Finish();
    }

    private static void PxNanoClinic(K k)
    {
        // A white clinic with a glowing cyan cross and a medical drone on its roof.
        k.Ground(4, 2, 92, 26, P.Dirt);
        ModernistWall(k, 6, 8, 80, 32);
        k.Rect(52, 14, 64, 28, P.Neon[2]); k.Rect(56, 10, 60, 32, P.Neon[2]);
        k.Rect(53, 15, 63, 27, P.Neon[3]);
        GlassBlock(k, 12, 12, 40, 26);
        k.Door(44, 9, 6, 10);
        k.Ellipse(70, 36, 4, 1.5f, Brushed);
        k.Finish();
    }

    private static void PxPlasmaTurret(K k)
    {
        // A black dome turret with twin cyan-glowing barrels.
        k.Ground(10, 2, 54, 8);
        k.Rect(16, 2, 48, 12, Brushed[1]); k.HLine(16, 48, 12, Brushed[3]);
        k.Ellipse(32, 14, 14, 10, DarkGlass, l => l.y >= 14);
        k.HLine(20, 44, 16, P.Neon[2]);
        int recoil = k.Frame % 2 == 1 ? 1 : 0;
        k.Rect(40 - recoil, 18, 58 - recoil, 19, Brushed[2]); k.Rect(40 - recoil, 21, 58 - recoil, 22, Brushed[2]);
        k.Px(58 - recoil, 18, P.Neon[3]); k.Px(58 - recoil, 21, P.Neon[3]);
        k.Door(28, 2, 8, 8);
        k.Finish();
        if (k.Frame % 2 == 1) { k.Px(60, 20, P.Neon[3]); k.Px(61, 20, P.White); }
    }

    private static void PxOrbitalUplink(K k)
    {
        // A tall mast with a big dish aimed at the sky: it calls down a beam from a satellite overhead.
        k.Ground(10, 2, 54, 8);
        GlassBlock(k, 22, 2, 42, 20);
        k.VLine(32, 20, 44, Brushed[2]);
        k.Ellipse(32, 48, 12, 5, Brushed);
        k.Ellipse(32, 48, 8, 3, new[] { Brushed[0], Brushed[1], Brushed[1], Brushed[2] });
        k.VLine(32, 50, 56, Brushed[3]); k.Px(32, 57, k.Frame % 2 == 0 ? P.Red[3] : P.White);
        k.Door(28, 3, 8, 9);
        k.Finish();
    }

    private static void PxMissileBattery(K k)
    {
        // A launcher of missiles on a raised rack; one slides out with each salvo.
        k.Ground(2, 2, 62, 8);
        k.Rect(8, 2, 56, 10, Brushed[1]); k.HLine(8, 56, 10, Brushed[3]);
        k.Rect(14, 11, 50, 13, Brushed[2]);
        for (int i = 0; i < 4; i++)
        {
            int y = 14 + i * 4, x0 = 18 + (k.Frame == 1 && i == 0 ? 6 : 0);
            k.Rect(x0, y, x0 + 26, y + 2, P.White); k.Rect(x0 + 24, y, x0 + 27, y + 2, P.Red[2]);
            k.Px(x0, y + 1, P.Fire[2]);
        }
        k.Finish();
    }

    private static void PxPlasmaTankWorks(K k)
    {
        // A great black hangar with a barrel roof; a plasma tank floats out on its glowing pad.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 18, Concrete);
        k.Stack(78, 30, 9, 44, Brushed);
        k.Ellipse(38, 46, 34, 20, Brushed, l => l.y >= 46);
        for (int x = 14; x <= 62; x += 12) for (int y = 47; y < 66; y++) { float u = (x - 38) / 34f, v = (y - 46) / 20f; if (u * u + v * v < 0.92f) k.Px(x, y, Brushed[1]); }
        GlassBlock(k, 4, 18, 72, 46); k.Shade(4, 18, 72, 46);
        k.HLine(4, 72, 47, Brushed[3]);
        k.Rect(18, 18, 56, 40, P.Coal[1]); k.HLine(17, 57, 41, Brushed[3]);
        k.Rect(24, 18, 50, 28, P.Coal[2]); k.Rect(28, 28, 44, 33, P.Coal[2]); k.HLine(24, 50, 22, P.Neon[1]);
        k.Ellipse(70, 7, 17, 3, P.Neon);
        int bob = k.Frame % 2;
        k.Ellipse(70, 13 + bob, 17, 6, DarkGlass); k.HLine(56, 84, 12 + bob, Brushed[2]);
        k.Ellipse(68, 20 + bob, 8, 5, Brushed); k.Line(72, 21 + bob, 93, 23 + bob, Brushed[2], 2); k.Px(94, 23 + bob, P.Neon[3]);
        for (int i = 0; i < k.Level + 1; i++) k.Barrel(6 + i * 7, 5);
        if (k.Level >= 2) k.Lamp(50, 5, 8, P.Neon[3]);
        if (k.Level >= 3) k.HLine(4, 72, 48, P.Gold[2]);
        k.Finish();
    }

    private static void PxAndroidLab(K k)
    {
        // A white lab with a glass bay where an android stands in a cradle, being brought online.
        k.Ground(4, 2, 60, 12, P.Dirt);
        ModernistWall(k, 8, 2, 56, 36);
        GlassBlock(k, 18, 4, 46, 32, false);
        k.Rect(28, 6, 36, 26, P.Synth[2]); k.Ellipse(32, 28, 3.5f, 3.5f, P.Synth);
        k.HLine(30, 34, 28, P.Neon[k.Frame % 2 == 0 ? 3 : 1]);
        Holo(k, 38, 20, 44, 28);
        k.Finish();
    }

    private static void PxJetHangar(K k)
    {
        // A hardened hangar, a control tower, and a runway where a jet waits with its burner lit.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 34, Concrete);
        k.Rect(5, 14, 91, 26, P.Iron[0]); for (int x = 9; x < 88; x += 10) k.HLine(x, x + 4, 20, P.White);
        for (int y = 36; y <= 68; y++) for (int x = 6; x <= 66; x++)
        {
            float u = (x - 36) / 30f, v = (y - 36) / 30f, d = u * u + v * v;
            if (d <= 1f) k.Px(x, y, d > 0.88f ? Concrete[3] : (x - 6) % 10 == 0 ? Concrete[1] : u < -0.35f ? Concrete[3] : Concrete[2]);
        }
        k.Rect(18, 36, 54, 55, P.Coal[1]); k.HLine(17, 55, 56, P.Gold[2]); k.Ellipse(36, 42, 12, 3, P.Chrome); k.Px(36, 46, P.Red[3]);
        k.Rect(74, 36, 84, 66, Concrete[2]); k.VLine(74, 36, 66, Concrete[3]); k.Rect(70, 66, 88, 76, P.Water[1]); k.HLine(70, 88, 76, P.Water[4]); k.Rect(70, 77, 88, 79, Concrete[3]);
        k.VLine(79, 80, 90, P.Iron[2]); k.Px(79, 91, k.Frame % 2 == 0 ? P.Red[3] : P.Red[1]);
        k.Polygon(new[] { new Vector2(44, 20), new Vector2(66, 20), new Vector2(40, 7) }, _ => P.Chrome[1]);
        k.Polygon(new[] { new Vector2(50, 22), new Vector2(64, 22), new Vector2(48, 32) }, _ => P.Chrome[2]);
        k.Ellipse(62, 21, 24, 3.4f, P.Chrome); k.Polygon(new[] { new Vector2(38, 21), new Vector2(46, 21), new Vector2(38, 32) }, _ => P.Chrome[2]);
        k.Ellipse(74, 23, 5, 2.2f, P.Water);
        if (k.Frame % 2 == 0) k.HLine(30, 37, 21, P.Fire[3]); else k.HLine(33, 37, 21, P.Fire[2]);
        for (int i = 0; i < k.Level; i++) k.Barrel(8 + i * 7, 28);
        if (k.Level >= 2) k.Lamp(90, 30, 14, P.Glow[3]);
        k.Finish();
    }
}
