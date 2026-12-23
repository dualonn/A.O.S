using System.Collections.Generic;
using UnityEngine;
using P = PixelPalette;
using K = BuildingKit;

/// <summary>
/// Astral Age buildings in pixel art: dark star-steel panels seamed with gold, glass domes, rings that
/// float and turn, lenses and dishes aimed at the sky, mana-blue light and white starlight.
/// Magic and machine as one.
/// </summary>
public static partial class PlaceholderArt
{
    private static readonly Dictionary<string, (PixelDrawer draw, int frames, float fps)> AstralBuildingArt =
        new Dictionary<string, (PixelDrawer, int, float)>
        {
            { "StarArcology", (PxStarArcology, 4, 3f) }, { "StarExchange", (PxStarExchange, 4, 4f) }, { "StarknightHall", (PxStarknightHall, 4, 4f) },
            { "TechnomancyCollege", (PxTechnomancyCollege, 4, 5f) }, { "SkylancerHangar", (PxSkylancerHangar, 4, 5f) }, { "AstralSanctum", (PxAstralSanctum, 4, 4f) },
            { "AstralLance", (PxAstralLance, 4, 6f) }, { "MeteorArray", (PxMeteorArray, 4, 4f) }, { "NovaBattery", (PxNovaBattery, 4, 6f) },
            { "StarFoundry", (PxStarFoundry, 4, 6f) }, { "ConstructWorks", (PxConstructWorks, 4, 5f) }, { "ThroneWorks", (PxThroneWorks, 4, 4f) },
            { "ConstructVault", (PxConstructVault, 4, 4f) }, { "Starport", (PxStarport, 4, 4f) }, { "AstralReactor", (PxAstralReactor, 4, 6f) },
            { "MeteorMine", (PxMeteorMine, 4, 5f) }, { "CoreForge", (PxCoreForge, 4, 6f) },
            { "ColonyHub", (PxColonyHub, 4, 4f) },
        };

    private static Color32[] Star => P.Astral;

    /// <summary>A block of dark star-steel panels: gold seams, a gold cap, a mana line along the foot and a star glinting.</summary>
    private static void StarSteel(K k, int x0, int y0, int x1, int y1)
    {
        for (int y = y0; y <= y1; y++)
            for (int x = x0; x <= x1; x++)
            {
                int pu = (x - x0) % 12;
                k.Px(x, y, pu == 0 ? Star[1] : pu < 3 ? Star[3] : (y - y0) % 10 == 0 ? Star[1] : Star[2]);
            }
        for (int x = x0 + 12; x < x1; x += 24) k.VLine(x, y0 + 2, y1 - 2, P.Gold[1]);
        k.HLine(x0, x1, y1, P.Gold[2]);
        k.HLine(x0, x1, y1 - 1, Star[3]);
        k.HLine(x0, x1, y0 + 1, P.Mana[k.Frame % 2 == 0 ? 2 : 1]);
        for (int x = x0 + 7; x < x1 - 2; x += 17) k.Px(x, (y0 + y1) / 2 + ((x / 17 + k.Frame) % 3), (x + k.Frame) % 2 == 0 ? P.White : P.Mana[3]);
    }

    /// <summary>A row of lit glass windows in a star-steel wall.</summary>
    private static void StarWindows(K k, int x0, int x1, int y, int h, int step)
    {
        for (int x = x0; x + 3 <= x1; x += step)
        {
            k.Rect(x, y, x + 3, y + h, P.Mana[1]);
            k.Rect(x, y + h - 1, x + 1, y + h, P.Mana[3]);
        }
    }

    /// <summary>A glass dome: blue glass with a gold frame and a glint.</summary>
    private static void GlassDome(K k, int cx, int yb, int rx, int ry)
    {
        k.Ellipse(cx, yb, rx, ry, new[] { P.Mana[0], P.Mana[1], P.Mana[2], P.Mana[3] }, l => l.y >= yb);
        for (int i = -1; i <= 1; i++) k.Line(cx + i * rx * 0.5f, yb, cx + i * rx * 0.2f, yb + ry, P.Gold[2]);
        k.HLine(cx - rx, cx + rx, yb, P.Gold[2]);
        k.Px(cx - rx / 2, yb + ry * 2 / 3, P.White);
    }

    /// <summary>A gold ring floating round a point, turning: its front half bright, its back half dim.</summary>
    private static void FloatingRing(K k, float cx, float cy, float rx, float ry)
    {
        float a = k.T * Mathf.PI * 2f;
        for (int i = 0; i < 48; i++)
        {
            float t = i / 48f * Mathf.PI * 2f;
            int x = Mathf.RoundToInt(cx + Mathf.Cos(t) * rx), y = Mathf.RoundToInt(cy + Mathf.Sin(t) * ry);
            bool front = Mathf.Sin(t) < 0;
            k.Px(x, y, front ? P.Gold[2] : P.Gold[0]);
        }
        int lx = Mathf.RoundToInt(cx + Mathf.Cos(a) * rx), ly = Mathf.RoundToInt(cy + Mathf.Sin(a) * ry);
        k.Px(lx, ly, P.White);
    }

    // ---------- Housing and money ----------

    private static void PxStarArcology(K k)
    {
        // A tall tower of star-steel and glass, rings of garden floating round it, a lens at its tip.
        k.Ground(2, 2, 62, 6);
        int floors = 8 + (k.Level >= 1 ? 1 : 0) + (k.Level >= 2 ? 1 : 0), top = 4 + floors * 7;
        StarSteel(k, 16, 4, 48, top);
        for (int f = 1; f < floors; f++) for (int i = 0; i < 3; i++) k.Rect(20 + i * 9, 6 + f * 7, 23 + i * 9, 9 + f * 7, (f + i + k.Frame) % 6 == 0 ? P.White : P.Mana[2]);
        for (int r = 0; r < 2; r++)
        {
            int ry = 20 + r * 26;
            k.Ellipse(32, ry, 26, 3, P.Leaf, l => l.y <= ry);   // a garden ring
            FloatingRing(k, 32, ry, 27, 3.5f);
        }
        k.Polygon(new[] { new Vector2(18, top + 1), new Vector2(46, top + 1), new Vector2(32, top + 12) }, l => l.x < 28 ? (Color32?)Star[3] : Star[2]);
        k.VLine(32, top + 12, top + 18, P.Steel[2]);
        k.Ellipse(32, top + 20, 2.5f, 2.5f, new[] { P.Gold[2], P.White, P.White, P.White });
        k.Door(28, 4, 8, 8);
        k.Finish();
    }

    private static void PxStarExchange(K k)
    {
        // A star-steel hall under a glass dome; a star-map of prices turns above it.
        k.Ground(2, 2, 62, 6);
        StarSteel(k, 6, 4, 58, 28);
        StarWindows(k, 10, 54, 14, 6, 9);
        GlassDome(k, 32, 28, 20, 12);
        k.Door(27, 4, 10, 9);
        float a = k.T * Mathf.PI * 2f;
        for (int i = 0; i < 4 + k.Level; i++)
        {
            float t = a * 0.5f + i * 1.3f;
            int x = Mathf.RoundToInt(32 + Mathf.Cos(t) * 22), y = Mathf.RoundToInt(50 + Mathf.Sin(t) * 4);
            k.Px(x, y, i % 2 == 0 ? P.Gold[3] : P.Mana[3]); k.Px(x + 1, y, P.Gold[2]);
        }
        k.Finish();
    }

    // ---------- Military ----------

    private static void PxStarknightHall(K k)
    {
        // A long star-steel hall, its door flanked by two upright blades of starlight.
        k.Ground(2, 2, 94, 30);
        StarSteel(k, 6, 6, 72, 30);
        StarWindows(k, 12, 66, 16, 8, 12);
        k.Rect(4, 31, 74, 34, Star[1]); k.HLine(4, 74, 34, P.Gold[2]);
        k.Door(34, 6, 9, 11);
        foreach (int x in new[] { 80, 88 })
        {
            k.Rect(x - 1, 6, x + 1, 9, P.Gold[2]);
            k.Rect(x, 10, x + 1, 32, (x + k.Frame) % 2 == 0 ? P.Arcane[3] : P.Arcane[2]);
            k.VLine(x, 10, 30, P.White);
        }
        k.Banner(72, 34, 12);
        k.Finish();
    }

    private static void PxTechnomancyCollege(K k)
    {
        // A glass-and-steel tower, spells running down its sides as light, a lecture hall, and target drones over the yard.
        k.Ground(2, 2, 94, 80, P.Dirt);
        k.Paving(8, 6, 88, 44, Star);
        StarSteel(k, 40, 48, 90, 66); k.Mass(40, 48, 90, 66, 14, Star);
        StarWindows(k, 46, 84, 54, 8, 8);
        StarSteel(k, 10, 44, 36, 82);
        for (int y = 48; y < 80; y++) if ((y + k.Frame * 3) % 9 < 2) { k.Px(13, y, P.Mana[3]); k.Px(33, y, P.Mana[3]); }
        StarWindows(k, 16, 30, 62, 6, 8);
        GlassDome(k, 23, 82, 14, 11);
        k.Door(17, 44, 12, 13, arched: true);
        for (int i = 0; i < 3 + Mathf.Min(k.Level, 1); i++)
        {
            int x = 46 + (i % 2) * 28, y = 14 + (i / 2) * 18, hover = (k.Frame + i) % 4 < 2 ? 0 : 1;
            k.Ellipse(x, y - 7, 5, 1.6f, P.Steel);
            k.Ellipse(x, y + hover, 7, 6, Star); k.Ellipse(x + 1, y + hover, 3, 3, P.Gold); k.Px(x + 1, y + hover, P.White);
            k.HLine(x - 10, x - 6, y + 4 + hover, Star[1]); k.HLine(x + 6, x + 10, y + 4 + hover, Star[1]);
        }
        int f = k.Frame;
        k.Line(30 + f * 5, 42 - f * 5, 35 + f * 5, 38 - f * 5, P.Gold[3], 2);
        if (k.Level >= 2) k.Banner(4, 6, 26);
        if (k.Level >= 3) k.HLine(40, 90, 66, P.Gold[2]);
        k.Finish();
    }

    private static void PxSkylancerHangar(K k)
    {
        // A tall curved hangar with a launch rail over its roof; a jetbike shoots off the end of the rail.
        k.Ground(2, 2, 94, 68, P.Dirt);
        k.Paving(5, 4, 91, 18, Concrete);
        k.Ellipse(44, 44, 38, 20, Star, l => l.y >= 44);
        for (int x = 18; x <= 70; x += 13) for (int y = 45; y < 64; y++) { float u = (x - 44) / 38f, v = (y - 44) / 20f; if (u * u + v * v < 0.92f) k.Px(x, y, Star[1]); }
        StarSteel(k, 6, 18, 82, 44); k.Shade(6, 18, 82, 44);
        k.HLine(5, 83, 45, P.Gold[2]);
        k.Rect(22, 18, 66, 37, P.Coal[1]); k.HLine(21, 67, 38, Star[3]);
        for (int x = 26; x < 66; x += 7) k.VLine(x, 18, 37, Star[1]);
        k.Window(10, 28, 7, 9); k.Window(72, 28, 7, 9);
        k.VLine(16, 56, 66, P.Steel[1]); k.VLine(72, 60, 76, P.Steel[1]);
        k.Line(8, 64, 93, 80, P.Steel[2], 3); k.Line(8, 65, 93, 81, P.Steel[3]);
        int t = (k.Frame * 14) % 56; int bx = 30 + t, by = 70 + t * 16 / 85;
        k.Rect(bx - 7, by, bx + 7, by + 4, Star[2]); k.HLine(bx - 7, bx + 7, by + 4, P.Gold[2]); k.Ellipse(bx, by + 7, 3, 3, P.Synth); k.Ellipse(bx - 10, by + 2, 3, 1.6f, P.Mana);
        for (int i = 0; i < k.Level + 1; i++) k.Crate(8 + i * 10, 6);
        if (k.Level >= 2) k.Lamp(90, 5, 14, P.Mana[3]);
        k.Finish();
    }

    private static void PxAstralSanctum(K k)
    {
        // A white dome on star-steel, a great lens at its crown focusing a shaft of starlight.
        k.Ground(4, 2, 92, 26, P.Dirt);
        StarSteel(k, 8, 4, 80, 22);
        k.Ellipse(44, 22, 30, 18, new[] { P.Moonstone[1], P.Moonstone[2], P.Moonstone[3], P.White }, l => l.y >= 22);
        k.HLine(14, 74, 22, P.Gold[2]);
        k.Ellipse(44, 42, 6, 2, new[] { P.Gold[1], P.Gold[2], P.Mana[3], P.White });
        if (k.Frame % 2 == 0) for (int y = 44; y < 62; y += 2) k.Px(44, y, y % 4 == 0 ? P.White : P.Gold[3]);
        k.Ellipse(44, 62, 3, 3, new[] { P.Gold[2], P.Gold[3], P.White, P.White });
        k.Door(39, 4, 10, 10);
        k.Finish();
    }

    // ---------- Towers (crewless: the machines do the shooting) ----------

    private static void PxAstralLance(K k)
    {
        // A needle of star-steel on a braced base, a gold lens at its tip that fires bolts of starlight.
        k.Ground(10, 2, 54, 8);
        StarSteel(k, 18, 2, 46, 12);
        for (int y = 13; y < 48; y++) { int half = Mathf.Max(2, 7 - (y - 13) / 6); k.HLine(32 - half, 32 + half, y, y % 7 == 0 ? P.Gold[2] : (y < 30 ? Star[2] : Star[3])); }
        k.Line(20, 12, 28, 30, Star[1]); k.Line(44, 12, 36, 30, Star[1]);
        for (int y = 16; y < 46; y += 6) k.Px(32, y, (y / 6 + k.Frame) % 2 == 0 ? P.Mana[3] : P.Mana[1]);
        k.Ellipse(32, 52, 4, 4, P.Gold);
        k.Ellipse(32, 52, 2, 2, k.Frame % 2 == 0 ? new[] { P.White, P.White, P.White, P.White } : P.Mana);
        k.Finish();
    }

    private static void PxMeteorArray(K k)
    {
        // A great dish of star-steel on a turret, aimed at the sky, a star glowing at its focus.
        k.Ground(10, 2, 54, 8);
        StarSteel(k, 22, 2, 42, 20);
        k.Rect(29, 20, 35, 30, Star[1]);
        int tilt = k.Frame % 4 < 2 ? 0 : 1;
        k.Polygon(new[] { new Vector2(12, 34 + tilt), new Vector2(52, 44 - tilt), new Vector2(44, 52 - tilt), new Vector2(20, 46 + tilt) },
            l => l.y < 40 ? (Color32?)Star[1] : Star[3]);
        k.Line(32, 42, 38, 58, P.Steel[2]);
        k.Ellipse(38, 59, 2.4f, 2.4f, new[] { P.Gold[2], P.Gold[3], P.White, P.White });
        if (k.Frame % 2 == 0) { k.Px(34, 62, P.Gold[3]); k.Px(42, 61, P.Gold[3]); }
        k.Door(28, 3, 8, 8);
        k.Finish();
    }

    private static void PxNovaBattery(K k)
    {
        // A squat star-steel tower with a little sun caught in a cage on its top.
        k.Ground(2, 2, 62, 8);
        StarSteel(k, 14, 2, 50, 24);
        k.Rect(10, 25, 54, 28, Star[1]); k.HLine(10, 54, 28, P.Gold[2]);
        int pulse = k.Frame % 2 == 0 ? 2 : 0;
        k.Ellipse(32, 38, 7 + pulse, 7 + pulse, new[] { P.Fire[2], P.Gold[2], P.Gold[3], P.White });
        k.Ellipse(32, 38, 3, 3, new[] { P.White, P.White, P.White, P.White });
        foreach (int x in new[] { 22, 27, 37, 42 }) k.VLine(x, 29, 47, Star[3]);
        k.HLine(20, 44, 48, Star[3]);
        k.Door(28, 3, 8, 8);
        k.Finish();
    }

    // ---------- Industry ----------

    private static void PxStarFoundry(K k)
    {
        // A star-steel foundry with twin furnace stacks; a great crucible tips molten starmetal into a mould.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 18, Concrete);
        StarSteel(k, 6, 18, 58, 46); k.Mass(6, 18, 58, 46, 14, Star);
        k.Stack(14, 58, 9, 22, Star); k.Stack(34, 58, 9, 16, Star);
        if (k.Frame % 2 == 0) { k.Ellipse(18, 84, 4, 2.4f, P.Mana); } else k.Ellipse(38, 78, 4, 2.4f, P.Mana);
        StarWindows(k, 40, 54, 30, 6, 8);
        k.Door(17, 18, 16, 19, arched: true); k.Rect(21, 18, 29, 27, P.Gold[k.Frame % 2 == 0 ? 3 : 2]);
        int tip = k.Frame % 4;
        k.VLine(64, 10, 50, P.Iron[2]); k.VLine(92, 10, 50, P.Iron[2]); k.HLine(64, 92, 50, P.Iron[3]); k.VLine(76, 40 - tip, 50, P.Iron[1]);
        k.Ellipse(76, 34 - tip, 11, 9, P.Iron, l => l.y <= 37 - tip); k.Ellipse(76, 37 - tip, 11, 3, P.Iron); k.Ellipse(76, 38 - tip, 8, 1.8f, P.Starmetal);
        k.Line(84, 36 - tip, 86, 16, P.Gold[3], 2);
        k.Rect(68, 7, 92, 14, P.Iron[1]); k.HLine(70, 90, 15, P.Starmetal[4]); k.HLine(84, 89, 16, P.White);
        for (int i = 0; i < 6; i++) k.Px(84 + k.R(-8, 8), 17 + k.R(0, 9), (i + k.Frame) % 2 == 0 ? P.White : P.Gold[3]);
        for (int i = 0; i < k.Level + 1; i++) { k.Rect(8 + i * 10, 6, 15 + i * 10, 9, P.Starmetal[4]); }
        k.Finish(60, 40);
    }

    private static void PxConstructWorks(K k)
    {
        // A works with a tall glass sawtooth roof; star-steel constructs carry gears along a line.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 18, Star);
        k.Stack(82, 40, 9, 40, Star);
        StarSteel(k, 6, 18, 90, 44); k.Shade(6, 18, 90, 44);
        k.Sawtooth(6, 78, 44, 22, 18, Star, P.Mana);
        k.Deck(78, 90, 44, 10, Star, 0);
        k.Door(40, 18, 16, 19, open: true); k.Rect(44, 18, 52, 24, P.Mana[k.Frame % 2 == 0 ? 2 : 1]);
        foreach (int wx in new[] { 12, 26, 63, 77 }) k.Window(wx, 27, 7, 9);
        k.Rect(6, 5, 90, 7, Star[1]); k.HLine(6, 90, 7, Star[3]);
        for (int i = 0; i < 3 + Mathf.Min(k.Level, 1); i++)
        {
            int x = 8 + ((i * 21 + k.Frame * 5) % 76), step = (k.Frame + i) % 2;
            k.Rect(x, 10, x + 3, 17, P.Synth[2]); k.VLine(x, 10, 17, P.Synth[3]); k.Ellipse(x + 1.5f, 20, 2.4f, 2.4f, P.Synth);
            k.Px(x + 2, 20, P.Mana[3]);
            k.VLine(x + step, 8, 10, P.Synth[1]); k.VLine(x + 3 - step, 8, 10, P.Synth[1]);
            k.Ellipse(x + 7, 14, 2.4f, 2.4f, P.Brass);
        }
        if (k.Level >= 2) k.Lamp(3, 6, 18, P.Mana[3]);
        if (k.Level >= 3) k.HLine(6, 90, 45, P.Gold[2]);
        k.Finish();
    }

    private static void PxThroneWorks(K k)
    {
        // A tall star-steel hall with a gold launch ring beside it; a throne-disc hovers there, crystals circling.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 18, Star);
        StarSteel(k, 4, 18, 48, 52); k.Mass(4, 18, 48, 52, 14, Star);
        GlassDome(k, 26, 67, 14, 12);
        k.Door(18, 18, 16, 22, arched: true); k.Window(8, 34, 6, 10); k.Window(40, 34, 6, 10);
        k.Ellipse(72, 14, 22, 7, new[] { P.Gold[1], P.Gold[2], Star[1], Star[1] }); k.Ellipse(72, 15, 17, 4.5f, P.Mana);
        int bob = k.Frame % 4 < 2 ? 0 : 2;
        k.Ellipse(72, 34 + bob, 18, 5, Star); k.HLine(55, 89, 34 + bob, P.Gold[2]);
        k.Rect(65, 36 + bob, 79, 56 + bob, Star[2]); k.VLine(65, 36 + bob, 56 + bob, Star[3]); k.Ellipse(72, 56 + bob, 7, 4, Star); k.Rect(68, 38 + bob, 76, 46 + bob, P.Red[1]); k.HLine(65, 79, 48 + bob, P.Gold[2]);
        k.Line(80, 40 + bob, 92, 42 + bob, Star[1], 3); k.Ellipse(93, 42 + bob, 2, 2, P.Gold);
        float a = k.T * Mathf.PI * 2f;
        for (int i = 0; i < 3; i++) { float t = a + i * 2.1f; k.Ellipse(72 + Mathf.Cos(t) * 21, 48 + bob + Mathf.Sin(t) * 6, 1.6f, 2.4f, P.Mana); }
        for (int y = 17; y < 29; y += 2) k.Px(72, y, P.Mana[3]);
        if (k.Level >= 2) k.Banner(4, 56, 18);
        if (k.Level >= 3) k.HLine(4, 48, 51, P.Gold[2]);
        k.Finish();
    }

    private static void PxConstructVault(K k)
    {
        // A sealed vault of star-steel; constructs stand waiting in its glowing alcoves.
        k.Ground(4, 2, 60, 12, P.Dirt);
        StarSteel(k, 6, 4, 58, 30);
        for (int i = 0; i < 3; i++)
        {
            int x = 12 + i * 16;
            k.Rect(x, 8, x + 9, 24, P.Coal[1]);
            k.Rect(x + 1, 9, x + 8, 9, (i + k.Frame) % 3 == 0 ? P.Mana[3] : P.Mana[1]);
            k.Rect(x + 3, 10, x + 6, 19, P.Synth[2]); k.Ellipse(x + 4.5f, 21, 2, 2, P.Synth);
            k.Px(x + 5, 21, P.Mana[3]);
        }
        k.Rect(4, 31, 60, 34, Star[1]); k.HLine(4, 60, 34, P.Gold[2]);
        k.Finish();
    }

    private static void PxStarport(K k)
    {
        // A landing apron with a control tower; a star frigate settles over its cradle, its drive glowing.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 34, Star);
        for (int x = 8; x < 90; x += 7) k.Px(x, 20, (x / 7 + k.Frame) % 3 == 0 ? P.White : P.Gold[3]);
        StarSteel(k, 6, 36, 22, 76); k.Mass(6, 36, 22, 76, 6, Star, 0);
        StarWindows(k, 9, 18, 44, 4, 6);
        GlassDome(k, 14, 83, 10, 8);
        k.Ellipse(58, 26, 26, 8, new[] { P.Gold[1], P.Gold[2], Star[2], Star[2] }); k.Ellipse(58, 27, 20, 5, P.Mana);
        int bob = k.Frame % 4 < 2 ? 0 : 2;
        k.Polygon(new[] { new Vector2(42, 48 + bob), new Vector2(62, 48 + bob), new Vector2(34, 34 + bob) }, _ => Star[1]);
        k.Polygon(new[] { new Vector2(32, 48 + bob), new Vector2(80, 46 + bob), new Vector2(94, 55 + bob), new Vector2(78, 64 + bob), new Vector2(34, 62 + bob) }, l => (Color32?)(l.y > 58 + bob ? Star[3] : l.y > 52 + bob ? Star[2] : Star[1]));
        k.HLine(34, 86, 54 + bob, P.Gold[2]);
        for (int x = 46; x < 76; x += 6) k.Rect(x, 57 + bob, x + 2, 58 + bob, P.Mana[3]);
        k.Polygon(new[] { new Vector2(44, 62 + bob), new Vector2(60, 63 + bob), new Vector2(38, 76 + bob) }, _ => Star[2]);
        k.Ellipse(29, 55 + bob, 3 + k.Frame % 2, 4, P.Mana);
        for (int i = 0; i < k.Level + 1; i++) k.Crate(26 + i * 11, 6);
        if (k.Level >= 2) k.Lamp(91, 6, 16, P.Mana[3]);
        k.Finish();
    }

    private static void PxAstralReactor(K k)
    {
        // A tall pair of star-steel rings turning round a captured leyline, held between two pylons.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Star);
        foreach (int px in new[] { 8, 76 })
        {
            StarSteel(k, px, 16, px + 12, 56); k.Mass(px, 16, px + 12, 56, 6, Star, 0);
            k.HLine(px, px + 12, 30, P.Gold[2]); k.HLine(px, px + 12, 44, P.Gold[2]);
            k.Ellipse(px + 6, 68, 4, 4, new[] { P.Arcane[2], P.Arcane[3], P.White, P.White });
        }
        k.Rect(30, 8, 66, 18, Star[1]); k.HLine(30, 66, 18, P.Gold[2]); k.Ellipse(48, 19, 14, 4, Star);
        for (int y = 20; y < 88; y++) { var c = (y + k.Frame * 4) % 6 < 3 ? P.Arcane[3] : P.Arcane[1]; k.Px(48, y, c); if (y < 70) k.Px(47, y, c); }
        for (int i = 0; i < 150; i++)
        {
            float a = i / 150f * Mathf.PI * 2f;
            var lit = (i + k.Frame * 9) % 37 < 9 ? P.White : Star[3];
            foreach (var (rx, ry) in new[] { (28f, 17f), (17f, 29f) })
            {
                float x = 48 + Mathf.Cos(a) * rx, y = 50 + Mathf.Sin(a) * ry;
                k.Px(Mathf.RoundToInt(x), Mathf.RoundToInt(y), lit); k.Px(Mathf.RoundToInt(x), Mathf.RoundToInt(y) - 1, P.Gold[2]);
            }
        }
        k.Ellipse(48, 50, 8, 8, new[] { P.Arcane[2], P.Mana[3], P.White, P.White });
        k.Line(21, 24, 32, 14, P.Coal[1], 2); k.Line(75, 24, 64, 14, P.Coal[1], 2);
        for (int i = 0; i < k.Level + 1; i++) k.Crate(8 + i * 10, 5);
        if (k.Level >= 2) k.Lamp(90, 5, 12, P.Mana[3]);
        k.Finish();
    }

    private static void PxMeteorMine(K k)
    {
        // A crater round a fallen meteorite; a star-steel crane cuts glowing slabs of starmetal from it.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Pit(10, 20, 60, 56);
        k.Ellipse(36, 38, 14, 10, P.Starmetal);
        for (int i = 0; i < 6; i++) k.Px(26 + (i * 7) % 20, 32 + (i * 5) % 12, (i + k.Frame) % 3 == 0 ? P.White : P.Gold[3]);
        int cut = k.Frame % 4;
        k.Line(36, 48, 40 + cut, 40, P.Mana[3], 1);
        k.VLine(76, 20, 60, Star[1]); k.HLine(46, 82, 60, Star[2]); k.HLine(46, 82, 59, P.Gold[2]);
        int lift = cut * 3;
        k.VLine(52, 48 - lift, 59, P.Steel[2]); k.Rect(49, 44 - lift, 55, 47 - lift, P.Starmetal[2]);
        for (int i = 0; i < 2 + k.Level; i++) k.Ellipse(14 + i * 9, 8, 4, 3, P.Starmetal);
        k.Finish();
    }

    private static void PxColonyHub(K k)
    {
        // The landed colony ship opened into a hub: a tall hull on landing legs, a great glass dome over
        // the gardens, a ramp down, solar wings and a beacon blinking on a mast.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 14, Concrete);
        k.VLine(74, 40, 86, P.Steel[2]); k.VLine(75, 40, 86, P.Steel[1]);
        k.Px(74, 87, k.Frame % 2 == 0 ? P.Red[3] : P.Red[1]); k.Px(75, 87, k.Frame % 2 == 0 ? P.Red[2] : P.Red[0]);
        for (int side = -1; side <= 1; side += 2)
        {
            int x0 = side < 0 ? 2 : 80, x1 = side < 0 ? 16 : 94;
            k.Rect(x0, 30, x1, 46, P.Mana[0]);
            for (int x = x0 + 2; x < x1; x += 3) k.VLine(x, 30, 46, P.Mana[1]);
            k.HLine(x0, x1, 38, P.Gold[1]); k.HLine(x0, x1, 46, P.Gold[2]); k.HLine(x0, x1, 47, P.Gold[3]);
        }
        foreach (int x in new[] { 18, 34, 62, 78 }) { k.Line(x, 6, x + (x < 48 ? 5 : -5), 22, Star[1], 3); k.HLine(x - 4, x + 4, 5, Star[2]); }
        GlassDome(k, 48, 44, 28, 26);
        for (int i = 0; i < 9; i++) k.Ellipse(30 + i * 4.5f, 49 + (i % 3) * 3, 2.6f, 2.4f, new[] { P.Leaf[0], P.Leaf[1], P.Leaf[2], P.Leaf[3] });
        k.Ellipse(48, 30, 36, 16, Star, l => l.y >= 22);
        StarSteel(k, 14, 20, 82, 36); k.Shade(14, 20, 82, 36);
        for (int x = 20; x < 80; x += 9) k.Window(x, 26, 5, 6);
        k.Line(46, 6, 58, 20, P.Steel[2], 5); k.Line(46, 7, 58, 21, P.Steel[3]);
        k.Rect(42, 20, 56, 32, P.Coal[1]); k.HLine(41, 57, 33, P.Gold[2]);
        for (int i = 0; i < k.Level + 1; i++) k.Crate(6 + i * 9, 5);
        if (k.Level >= 2) k.Lamp(88, 5, 12, P.Mana[3]);
        k.Finish();
    }

    private static void PxCoreForge(K k)
    {
        // A star-steel forge under a great glass dome; finished cores glow on a tall rack beside it.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Star);
        GlassDome(k, 31, 54, 22, 22);
        k.Ellipse(31, 62, 6, 6, new[] { P.Mana[1], P.Mana[2], P.Mana[3], P.White });
        StarSteel(k, 6, 16, 56, 42); k.Mass(6, 16, 56, 42, 14, Star);
        k.Door(24, 16, 15, 17, arched: true); k.Rect(28, 17, 34, 24, P.Mana[k.Frame % 2 == 0 ? 3 : 2]);
        k.Window(11, 27, 7, 8); k.Window(46, 27, 7, 8);
        k.Rect(62, 8, 92, 14, Star[1]); k.HLine(62, 92, 14, Star[3]);
        k.VLine(63, 14, 62, Star[2]); k.VLine(91, 14, 62, Star[2]); k.HLine(61, 93, 63, P.Gold[2]); k.HLine(61, 93, 64, P.Gold[3]);
        for (int shelf = 0; shelf < 3; shelf++)
        {
            k.HLine(63, 91, 22 + shelf * 14, Star[3]);
            for (int i = 0; i < 2 + Mathf.Min(k.Level, 1); i++)
            {
                int x = 68 + i * 8, y = 27 + shelf * 14;
                k.Ellipse(x, y, 3.2f, 3.2f, Star); k.Px(x, y, (i + shelf + k.Frame) % 2 == 0 ? P.White : P.Mana[3]);
            }
        }
        if (k.Level >= 2) k.Lamp(4, 6, 16, P.Mana[3]);
        k.Finish();
    }
}
