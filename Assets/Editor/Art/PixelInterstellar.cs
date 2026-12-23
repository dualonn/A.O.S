using System.Collections.Generic;
using UnityEngine;
using P = PixelPalette;
using K = BuildingKit;

/// <summary>
/// Interstellar Age buildings in pixel art: dark slate with seams of teal phase-light, stones
/// floating in slow orbits, rings of bent space and doorways onto other skies. Space folded.
/// </summary>
public static partial class PlaceholderArt
{
    private static readonly Dictionary<string, (PixelDrawer draw, int frames, float fps)> InterstellarBuildingArt =
        new Dictionary<string, (PixelDrawer, int, float)>
        {
            { "RiftSpire", (PxRiftSpire, 4, 3f) }, { "FoldExchange", (PxFoldExchange, 4, 4f) }, { "RiftbladeHall", (PxRiftbladeHall, 4, 4f) },
            { "GravityAcademy", (PxGravityAcademy, 4, 4f) }, { "LeviathanRoost", (PxLeviathanRoost, 4, 3f) }, { "TempleOfPaths", (PxTempleOfPaths, 4, 4f) },
            { "PhaseLance", (PxPhaseLance, 4, 6f) }, { "GravityLens", (PxGravityLens, 4, 4f) }, { "RiftMortar", (PxRiftMortar, 4, 6f) },
            { "FoldForge", (PxFoldForge, 4, 6f) }, { "PrismWorks", (PxPrismWorks, 4, 5f) }, { "PyramidForge", (PxPyramidForge, 4, 4f) },
            { "PrismVault", (PxPrismVault, 4, 4f) }, { "FoldYard", (PxFoldYard, 4, 4f) }, { "RiftTap", (PxRiftTap, 4, 6f) },
            { "RiftstoneQuarry", (PxRiftstoneQuarry, 4, 5f) }, { "WarpCellPlant", (PxWarpCellPlant, 4, 6f) },
        };

    private static Color32[] Ph => P.Phase;
    private static readonly Color32[] DarkSlate = { P.Hex("14161e"), P.Hex("22263a"), P.Hex("323850"), P.Hex("4a5270") };

    /// <summary>A block of dark slate with teal light running in its seams, pulsing.</summary>
    private static void PhaseSlate(K k, int x0, int y0, int x1, int y1)
    {
        for (int y = y0; y <= y1; y++)
            for (int x = x0; x <= x1; x++)
            {
                bool seam = (y - y0) % 8 == 0 || ((x - x0) % 16) == 0;
                k.Px(x, y, seam ? ((x + y + k.Frame * 3) % 9 < 3 ? Ph[3] : Ph[1]) : x < x0 + 2 ? DarkSlate[3] : DarkSlate[2]);
            }
        k.HLine(x0, x1, y1, Ph[2]);
    }

    /// <summary>A stone floating in a slow orbit round a point.</summary>
    private static void Orbiter(K k, float cx, float cy, float rx, float ry, float phase, int size)
    {
        float t = k.T * Mathf.PI * 2f + phase;
        float x = cx + Mathf.Cos(t) * rx, y = cy + Mathf.Sin(t) * ry;
        k.Ellipse(x, y, size, size * 0.8f, new[] { DarkSlate[1], DarkSlate[2], DarkSlate[3], Ph[3] });
    }

    /// <summary>A doorway onto another sky: a frame round a patch of stars.</summary>
    private static void SkyDoor(K k, int x, int y, int w, int h)
    {
        k.Rect(x - 1, y, x + w, y + h + 1, Ph[2]);
        k.Rect(x, y, x + w - 1, y + h, P.Hex("06081a"));
        for (int i = 0; i < 5; i++) k.Px(x + 1 + (i * 7 + k.Frame) % Mathf.Max(1, w - 2), y + 1 + (i * 5) % Mathf.Max(1, h - 1), i % 2 == 0 ? P.White : Ph[3]);
    }

    private static void PxRiftSpire(K k)
    {
        k.Ground(2, 2, 62, 6);
        int floors = 10 + (k.Level >= 1 ? 1 : 0) + (k.Level >= 2 ? 1 : 0), top = 4 + floors * 7;
        PhaseSlate(k, 18, 4, 46, top);
        for (int f = 1; f < floors; f++) for (int i = 0; i < 2; i++) SkyDoor(k, 22 + i * 12, 6 + f * 7, 6, 4);
        k.Polygon(new[] { new Vector2(16, top + 1), new Vector2(48, top + 1), new Vector2(32, top + 22) }, l => l.x < 30 ? (Color32?)DarkSlate[3] : DarkSlate[2]);
        k.Px(32, top + 23, Ph[3]);
        Orbiter(k, 32, top + 10, 22, 4, 0f, 2);
        Orbiter(k, 32, top - 20, 20, 3, 2.1f, 2);
        k.Door(28, 4, 8, 8);
        k.Finish();
    }

    private static void PxFoldExchange(K k)
    {
        k.Ground(2, 2, 62, 6);
        PhaseSlate(k, 6, 4, 58, 28);
        SkyDoor(k, 12, 10, 12, 12); SkyDoor(k, 40, 10, 12, 12);
        k.Door(28, 4, 8, 9);
        // crates appearing in the air over it, then landing
        int f = k.Frame;
        for (int i = 0; i < 3 + k.Level; i++) { int x = 10 + i * 12, y = 40 + ((f + i) % 4) * 3; k.Rect(x, y, x + 5, y + 4, (f + i) % 4 == 0 ? Ph[3] : P.Wood[2]); }
        k.Finish();
    }

    private static void PxRiftbladeHall(K k)
    {
        k.Ground(2, 2, 94, 30);
        PhaseSlate(k, 6, 6, 72, 30);
        SkyDoor(k, 34, 6, 10, 14);
        for (int i = 0; i < 3; i++) SkyDoor(k, 12 + i * 8, 16, 4, 8);
        for (int i = 0; i < 3; i++) SkyDoor(k, 52 + i * 6, 16, 3, 8);
        // a blade of broken light standing at the door
        for (int y = 8; y < 34; y += 3) k.VLine(82, y, y + 1, (y / 3 + k.Frame) % 2 == 0 ? Ph[3] : Ph[2]);
        k.HLine(78, 86, 10, Ph[1]);
        k.Banner(72, 30, 12);
        k.Finish();
    }

    private static void PxGravityAcademy(K k)
    {
        // A slate spire with stones orbiting it, over a paved yard where students hold boulders in the air.
        k.Ground(2, 2, 94, 80, P.Dirt);
        k.Paving(8, 6, 88, 48, Concrete);
        PhaseSlate(k, 40, 52, 90, 68); k.Mass(40, 52, 90, 68, 14, DarkSlate);
        foreach (int wx in new[] { 48, 60, 72 }) k.Window(wx, 56, 6, 8);
        PhaseSlate(k, 10, 46, 36, 88); k.Mass(10, 46, 36, 88, 8, DarkSlate, 0);
        k.Door(17, 46, 12, 14, arched: true); k.Window(20, 66, 6, 10);
        for (int i = 0; i < 5; i++) Orbiter(k, 23, 80, 22, 7, i * 1.26f, 3);
        for (int i = 0; i < 3 + Mathf.Min(k.Level, 1); i++)
        {
            int x = 40 + (i % 2) * 32, y = 14 + (i / 2) * 20, bob = (k.Frame + i) % 4 < 2 ? 0 : 3;
            k.Ellipse(x, y - 3, 10, 3, DarkSlate); k.Ellipse(x, y - 2, 7, 2, new[] { Ph[0], Ph[1], Ph[2], Ph[3] });
            for (int yy = y; yy < y + bob + 6; yy += 2) k.Px(x, yy, Ph[3]);
            k.Ellipse(x, y + bob + 9, 6, 5, P.Stone);
        }
        if (k.Level >= 1) k.Banner(4, 6, 26);
        if (k.Level >= 2) { k.Lamp(56, 6, 14, Ph[3]); k.Lamp(90, 6, 14, Ph[3]); }
        if (k.Level >= 3) k.HLine(40, 90, 69, P.Gold[2]);
        k.Finish();
    }

    private static void PxLeviathanRoost(K k)
    {
        // A great frame of rings between two slate towers where a star whale rests, its spots slowly pulsing.
        k.Ground(2, 2, 94, 68, P.Dirt);
        k.Paving(5, 4, 91, 18, Concrete);
        PhaseSlate(k, 4, 10, 20, 70); k.Mass(4, 10, 20, 70, 8, DarkSlate, 0);
        PhaseSlate(k, 76, 10, 92, 70); k.Mass(76, 10, 92, 70, 8, DarkSlate, 0);
        k.Ellipse(48, 12, 24, 6, DarkSlate); k.Ellipse(48, 13, 18, 3, new[] { Ph[0], Ph[1], Ph[2], Ph[3] });
        for (int i = 0; i < 100; i++) { float a = i / 100f * Mathf.PI * 2f; k.Px(Mathf.RoundToInt(48 + Mathf.Cos(a) * 29), Mathf.RoundToInt(46 + Mathf.Sin(a) * 22), (i + k.Frame * 6) % 20 < 6 ? Ph[3] : Ph[1]); }
        var whale = P.Whale;
        int bob = k.Frame % 4 < 2 ? 0 : 2;
        k.Polygon(new[] { new Vector2(30, 44 + bob), new Vector2(17, 57 + bob), new Vector2(22, 44 + bob), new Vector2(17, 31 + bob) }, _ => whale[1]);
        k.Ellipse(50, 44 + bob, 26, 12, whale); k.Ellipse(53, 38 + bob, 19, 4, new[] { whale[2], whale[3], whale[3], P.White });
        k.Polygon(new[] { new Vector2(46, 38 + bob), new Vector2(56, 38 + bob), new Vector2(42, 26 + bob) }, _ => whale[1]);
        k.Px(68, 47 + bob, P.White); k.Px(69, 47 + bob, P.Coal[0]); k.HLine(66, 74, 40 + bob, whale[0]);
        for (int i = 0; i < 6; i++) k.Px(34 + i * 5, 50 + bob + (i % 2), (i + k.Frame) % 2 == 0 ? P.White : whale[3]);
        foreach (int tx in new[] { 12, 84 }) for (int y = 20; y < 64; y += 14) k.Window(tx - 3, y, 6, 7);
        for (int i = 0; i < k.Level + 1; i++) k.Crate(26 + i * 11, 5);
        k.Finish();
    }

    private static void PxTempleOfPaths(K k)
    {
        k.Ground(4, 2, 92, 26, P.Dirt);
        PhaseSlate(k, 8, 4, 80, 30);
        // corridors folding into one another: nested doorways shrinking into the distance
        for (int i = 0; i < 4; i++) SkyDoor(k, 30 + i * 4, 6 + i * 2, 28 - i * 8, 20 - i * 4);
        k.Polygon(new[] { new Vector2(6, 31), new Vector2(82, 31), new Vector2(44, 44) }, l => l.y < 34 ? (Color32?)DarkSlate[1] : DarkSlate[2]);
        k.Px(44, 45, Ph[3]);
        k.Finish();
    }

    private static void PxPhaseLance(K k)
    {
        k.Ground(10, 2, 54, 8);
        PhaseSlate(k, 18, 2, 46, 12);
        bool there = k.Frame % 2 == 0;
        for (int y = 13; y < 48; y++) { int half = Mathf.Max(1, 6 - (y - 13) / 7); if (there || y % 3 != 0) k.HLine(32 - half, 32 + half, y, y % 6 == 0 ? Ph[3] : Ph[2]); }
        k.Ellipse(32, 52, 3, 3, new[] { Ph[2], Ph[3], P.White, P.White });
        k.Finish();
    }

    private static void PxGravityLens(K k)
    {
        k.Ground(10, 2, 54, 8);
        PhaseSlate(k, 26, 2, 38, 36);
        for (int i = 0; i < 48; i++)
        {
            float t = i / 48f * Mathf.PI * 2f;
            k.Px(Mathf.RoundToInt(32 + Mathf.Cos(t) * 14), Mathf.RoundToInt(48 + Mathf.Sin(t) * 10), (i + k.Frame * 4) % 12 < 4 ? Ph[3] : Ph[1]);
        }
        k.Ellipse(32, 48, 5, 4, new[] { P.Coal[0], P.Coal[0], Ph[0], Ph[1] });
        k.Finish();
    }

    private static void PxRiftMortar(K k)
    {
        k.Ground(2, 2, 62, 8);
        PhaseSlate(k, 14, 2, 50, 24);
        k.Ellipse(32, 25, 18, 10, new[] { DarkSlate[1], DarkSlate[2], DarkSlate[3], DarkSlate[3] }, l => l.y >= 25);
        // a crack in the dome with a rift showing through
        var r = P.Rift;
        k.Line(26, 26, 32, 34, r[3], 2); k.Line(32, 34, 38, 28, r[3], 2);
        if (k.Frame % 2 == 0) k.Ellipse(32, 31, 3, 2, new[] { r[2], r[3], P.White, P.White });
        k.Door(28, 3, 8, 8);
        k.Finish();
    }

    private static void PxFoldForge(K k)
    {
        // A slate forge with twin seam-lit stacks; a bar of metal passes in and out of a fold, again and again.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Concrete);
        k.Stack(12, 52, 9, 32, DarkSlate, Ph); k.Stack(28, 52, 9, 22, DarkSlate, Ph);
        PhaseSlate(k, 6, 16, 60, 42); k.Mass(6, 16, 60, 42, 16, DarkSlate);
        k.Door(24, 16, 16, 18, open: true); k.Rect(28, 16, 36, 24, Ph[k.Frame % 2 == 0 ? 3 : 2]);
        int f = k.Frame;
        k.Rect(64, 6, 92, 14, DarkSlate[2]); k.HLine(64, 92, 14, Ph[2]);
        k.Ellipse(70, 34, 7, 18, DarkSlate); k.Ellipse(70, 34, 5, 15, new[] { P.Coal[0], P.Coal[0], Ph[1], Ph[3] });
        k.Ellipse(87, 34, 7, 18, DarkSlate); k.Ellipse(87, 34, 5, 15, new[] { P.Coal[0], P.Coal[0], Ph[1], Ph[3] });
        k.Rect(70 + f * 4, 31, 76 + f * 4, 36, P.Steel[2]); k.HLine(70 + f * 4, 76 + f * 4, 36, P.White);
        for (int i = 0; i < 2 + k.Level; i++) { k.Rect(8 + i * 10, 6, 15 + i * 10, 9, P.Steel[2]); k.HLine(8 + i * 10, 15 + i * 10, 9, P.White); }
        if (k.Level >= 3) k.HLine(6, 60, 43, P.Gold[2]);
        k.Finish(60, 40);
    }

    private static void PxPrismWorks(K k)
    {
        // A slate works crowned with great riftstone prisms; workers cut and carry crystal out front.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 18, Concrete);
        PhaseSlate(k, 6, 18, 90, 42); k.Mass(6, 18, 90, 42, 18, DarkSlate);
        for (int i = 0; i < 3; i++)
        {
            int x = 22 + i * 26, h = i == 1 ? 32 : 22;
            k.Ellipse(x, 52, 9, 3, P.Steel);
            k.Polygon(new[] { new Vector2(x - 6, 52), new Vector2(x + 6, 52), new Vector2(x + 7, 52 + h - 8), new Vector2(x, 52 + h), new Vector2(x - 7, 52 + h - 8) },
                l => l.x < x - 2 ? (Color32?)P.Riftstone[3] : l.x < x + 3 ? P.Riftstone[2] : P.Riftstone[1]);
            if ((k.Frame + i) % 4 == 0) k.Px(x - 3, 52 + h - 8, P.White);
        }
        k.Door(42, 18, 12, 15);
        foreach (int wx in new[] { 14, 28, 62, 76 }) k.Window(wx, 26, 7, 8);
        for (int i = 0; i < 3; i++)
        {
            int x = 10 + ((i * 24 + k.Frame * 5) % 72);
            k.Polygon(new[] { new Vector2(x, 6), new Vector2(x + 4, 6), new Vector2(x + 5, 13), new Vector2(x + 2, 17), new Vector2(x - 1, 13) },
                l => l.x < x + 2 ? (Color32?)P.Riftstone[3] : P.Riftstone[2]);
            k.Ellipse(x + 8, 9, 2.4f, 2.4f, P.Brass);
        }
        if (k.Level >= 1) { k.Lamp(4, 6, 14, Ph[3]); }
        if (k.Level >= 2) { k.Lamp(92, 6, 14, Ph[3]); }
        if (k.Level >= 3) k.HLine(6, 90, 43, P.Gold[2]);
        k.Finish();
    }

    private static void PxPyramidForge(K k)
    {
        // A tall slate pyramid with lit courses, a capstone floating over it and a smaller one hovering on a pad.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 14, Concrete);
        k.Polygon(new[] { new Vector2(3, 14), new Vector2(65, 14), new Vector2(34, 72) }, l => l.x < 26 ? (Color32?)DarkSlate[3] : l.x < 46 ? DarkSlate[2] : DarkSlate[1]);
        for (int i = 1; i < 6; i++) { int y = 14 + i * 9, half = (72 - y) * 31 / 58; k.HLine(34 - half, 34 + half, y, Ph[(i + k.Frame) % 3 == 0 ? 3 : 1]); }
        int bob = k.Frame % 4 < 2 ? 0 : 2;
        k.Polygon(new[] { new Vector2(28, 75 + bob), new Vector2(40, 75 + bob), new Vector2(34, 87 + bob) }, l => l.x < 34 ? (Color32?)Ph[3] : Ph[2]);
        k.Door(27, 14, 14, 16, open: true); k.Rect(30, 14, 38, 22, Ph[2]);
        k.Polygon(new[] { new Vector2(66, 28 + bob), new Vector2(92, 28 + bob), new Vector2(79, 56 + bob) }, l => l.x < 76 ? (Color32?)P.Coal[2] : P.Coal[1]);
        k.HLine(66, 91, 28 + bob, Ph[3]);
        k.Ellipse(79, 14, 14, 4, DarkSlate); k.Ellipse(79, 15, 10, 2.4f, new[] { Ph[0], Ph[1], Ph[2], Ph[3] });
        k.VLine(79, 18, 25, Ph[(k.Frame % 2) + 2]);
        for (int i = 0; i < k.Level + 1; i++) k.Crate(48 + i * 10, 6);
        k.Finish();
    }

    private static void PxPrismVault(K k)
    {
        k.Ground(4, 2, 60, 12, P.Dirt);
        PhaseSlate(k, 6, 4, 58, 30);
        for (int i = 0; i < 3; i++)
        {
            int x = 12 + i * 16;
            SkyDoor(k, x, 8, 9, 16);
            k.Polygon(new[] { new Vector2(x + 2, 10), new Vector2(x + 7, 10), new Vector2(x + 6, 20), new Vector2(x + 4, 23), new Vector2(x + 3, 20) },
                l => (Color32?)P.Riftstone[(i + k.Frame) % 2 == 0 ? 3 : 2]);
        }
        k.Finish();
    }

    private static void PxFoldYard(K k)
    {
        // A dockyard: a seam-lit control tower and a great ring on the apron with a cruiser's prow sliding through.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 6, 91, 36, Concrete);
        for (int x = 6; x < 90; x += 8) { k.Line(x, 8, x + 5, 13, P.Gold[2], 2); }
        PhaseSlate(k, 6, 38, 30, 74); k.Mass(6, 38, 30, 74, 10, DarkSlate, 0);
        k.Rect(4, 64, 32, 74, P.Water[1]); k.HLine(4, 32, 74, P.Water[4]); k.HLine(4, 32, 64, Ph[2]);
        k.Door(12, 38, 12, 13);
        k.Rect(44, 36, 80, 42, DarkSlate[2]); k.HLine(44, 80, 42, Ph[2]);
        for (int i = 0; i < 90; i++)
        {
            float t = i / 90f * Mathf.PI * 2f;
            var c = (i + k.Frame * 7) % 22 < 7 ? Ph[3] : Ph[1];
            k.Px(Mathf.RoundToInt(62 + Mathf.Cos(t) * 18), Mathf.RoundToInt(64 + Mathf.Sin(t) * 26), c);
            k.Px(Mathf.RoundToInt(62 + Mathf.Cos(t) * 16), Mathf.RoundToInt(64 + Mathf.Sin(t) * 24), DarkSlate[3]);
        }
        int slide = k.Frame * 3;
        k.Polygon(new[] { new Vector2(52 + slide, 56), new Vector2(84 + slide, 62), new Vector2(52 + slide, 74) }, l => (Color32?)(l.y > 66 ? P.Steel[3] : l.y > 61 ? P.Steel[2] : P.Steel[1]));
        for (int i = 0; i < 3; i++) k.Px(57 + slide + i * 6, 63, Ph[3]);
        for (int i = 0; i < 2 + k.Level; i++) k.Crate(34 + i * 11, 20);
        if (k.Level >= 2) { k.Lamp(36, 24, 18, Ph[3]); k.Lamp(90, 24, 18, Ph[3]); }
        k.Finish();
    }

    private static void PxRiftTap(K k)
    {
        k.Ground(2, 2, 94, 40, P.Dirt);
        var r = P.Rift;
        foreach (var (x, y) in new[] { (20, 6), (76, 6), (20, 30), (76, 30) }) { k.Rect(x - 2, y, x + 2, y + 10, DarkSlate[2]); k.Px(x, y + 10, Ph[3]); }
        k.Ellipse(48, 22, 9, 12, new[] { r[0], r[1], r[2], r[3] });
        k.Ellipse(48, 22, 4, 7, new[] { P.Coal[0], P.Coal[0], r[1], r[2] });
        int f = k.Frame;
        foreach (var (x, y) in new[] { (20, 16), (76, 16), (20, 40), (76, 40) })
            k.Px(Mathf.RoundToInt(Mathf.Lerp(x, 48, (f % 4) / 4f)), Mathf.RoundToInt(Mathf.Lerp(y, 22, (f % 4) / 4f)), Ph[3]);
        k.Finish();
    }

    private static void PxRiftstoneQuarry(K k)
    {
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Pit(10, 20, 60, 56);
        for (int i = 0; i < 6; i++)
        {
            int x = 18 + (i * 13) % 40, y = 26 + (i * 7) % 24;
            if ((i + k.Frame) % 3 == 0) continue;   // flickering half out of the world
            k.Polygon(new[] { new Vector2(x, y), new Vector2(x + 2, y + 6), new Vector2(x + 4, y) }, _ => P.Riftstone[2]);
            k.Px(x + 2, y + 1, P.Riftstone[3]);
        }
        k.VLine(76, 20, 60, DarkSlate[1]); k.HLine(46, 82, 60, DarkSlate[2]); k.HLine(46, 82, 59, Ph[2]);
        int lift = (k.Frame % 4) * 3;
        k.VLine(52, 48 - lift, 59, P.Steel[2]); k.Rect(49, 44 - lift, 55, 47 - lift, P.Riftstone[2]);
        for (int i = 0; i < 2 + k.Level; i++) k.Ellipse(14 + i * 9, 8, 4, 3, P.Riftstone);
        k.Finish();
    }

    private static void PxWarpCellPlant(K k)
    {
        // A slate works with a warp coil on its roof; finished cells are charged in a tall rack.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 18, Concrete);
        PhaseSlate(k, 6, 18, 56, 44); k.Mass(6, 18, 56, 44, 14, DarkSlate);
        k.Door(23, 18, 14, 17, arched: true); k.Window(10, 28, 8, 8); k.Window(43, 28, 8, 8);
        k.Ellipse(31, 62, 12, 4, DarkSlate);
        k.Ellipse(31, 70, 14, 10, new[] { Ph[0], Ph[1], Ph[2], Ph[3] }); k.Ellipse(31, 70, 9, 6, new[] { P.Coal[0], P.Coal[0], P.Coal[1], Ph[1] });
        float a = k.T * Mathf.PI * 2f;
        for (int i = 0; i < 3; i++) k.Px(Mathf.RoundToInt(31 + Mathf.Cos(a + i * 2.1f) * 11), Mathf.RoundToInt(70 + Mathf.Sin(a + i * 2.1f) * 8), P.White);
        k.Rect(62, 8, 92, 14, DarkSlate[2]); k.HLine(62, 92, 14, Ph[2]);
        k.VLine(63, 14, 62, DarkSlate[3]); k.VLine(91, 14, 62, DarkSlate[3]); k.HLine(61, 93, 63, Ph[2]); k.HLine(61, 93, 64, Ph[3]);
        for (int shelf = 0; shelf < 3; shelf++)
        {
            k.HLine(63, 91, 17 + shelf * 15, Ph[1]);
            for (int i = 0; i < 3 + Mathf.Min(k.Level, 1); i++)
            {
                int x = 65 + i * 7, y = 18 + shelf * 15;
                k.Rect(x, y, x + 3, y + 9, Ph[1]); k.HLine(x, x + 3, y + 10, P.Steel[3]);
                k.VLine(x + 1, y + 1, y + 2 + ((i + shelf + k.Frame) % 4) * 2, Ph[3]);
            }
        }
        k.Pipe(56, 24, 62, 24, DarkSlate);
        if (k.Level >= 2) k.Lamp(4, 6, 16, Ph[3]);
        k.Finish();
    }
}
