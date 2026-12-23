using System.Collections.Generic;
using UnityEngine;
using P = PixelPalette;
using K = BuildingKit;

/// <summary>
/// Modern Age buildings in pixel art: poured concrete and red brick, corrugated-iron sheds, sandbags,
/// art-deco trim, and (the dieselpunk layer) great riveted walker gantries and smoking diesel stacks.
/// </summary>
public static partial class PlaceholderArt
{
    private static readonly Dictionary<string, (PixelDrawer draw, int frames, float fps)> ModernBuildingArt =
        new Dictionary<string, (PixelDrawer, int, float)>
        {
            { "ApartmentBlock", (PxApartmentBlock, 4, 3f) }, { "CentralBank", (PxCentralBank, 4, 3f) },
            { "InfantryBarracks", (PxInfantryBarracks, 4, 4f) }, { "MachineGunSchool", (PxMachineGunSchool, 4, 6f) },
            { "MotorPool", (PxMotorPool, 4, 4f) }, { "FieldHospital", (PxFieldHospital, 4, 3f) },
            { "Pillbox", (PxPillbox, 4, 8f) }, { "SteelMill", (PxSteelMill, 4, 6f) },
            { "TankFactory", (PxTankFactory, 4, 6f) }, { "WalkerWorks", (PxWalkerWorks, 4, 5f) },
            { "Factory", (PxFactory, 4, 6f) }, { "OilWell", (PxOilWell, 4, 4f) }, { "Refinery", (PxRefinery, 4, 6f) },
        };

    private static readonly Color32[] Concrete = { P.Hex("4c4c4e"), P.Hex("78787a"), P.Hex("a2a29e"), P.Hex("c8c8c2") };

    private static void ConcreteBlock(K k, int x0, int y0, int x1, int y1)
    {
        for (int y = y0; y <= y1; y++)
            for (int x = x0; x <= x1; x++)
                k.Px(x, y, (x - x0) % 12 == 0 || (y - y0) % 9 == 0 ? Concrete[1] : ((x * 7 + y * 3) % 29 == 0 ? Concrete[1] : x < x0 + 3 ? Concrete[3] : Concrete[2]));
    }

    /// <summary>A shed of ribbed corrugated iron.</summary>
    private static void Corrugated(K k, int x0, int y0, int x1, int y1, Color32[] ramp = null)
    {
        ramp ??= P.Iron;
        for (int y = y0; y <= y1; y++)
            for (int x = x0; x <= x1; x++)
                k.Px(x, y, (x - x0) % 3 == 0 ? ramp[1] : (x - x0) % 3 == 1 ? ramp[3] : ramp[2]);
    }

    private static void Sandbags(K k, int x0, int x1, int y, int rows = 2)
    {
        for (int r = 0; r < rows; r++)
            for (int x = x0 + (r % 2) * 3; x <= x1; x += 6) k.Ellipse(x, y + r * 4, 3.5f, 2.4f, P.Khaki);
    }

    // ---------- Housing and money ----------

    private static void PxApartmentBlock(K k)
    {
        // A tall brick apartment block with steel-framed windows, balconies and a flat roof with a water tank.
        k.Ground(2, 2, 62, 6);
        int floors = 5 + (k.Level >= 1 ? 1 : 0), top = 4 + floors * 9;
        GeorgianWall(k, 4, 4, 60, top);
        k.Rect(4, 4, 60, 7, Concrete[2]);
        k.Door(28, 5, 8, 10);
        for (int f = 1; f < floors; f++)
            for (int i = 0; i < 4; i++)
            {
                int x = 8 + i * 13, y = 6 + f * 9;
                k.Rect(x, y, x + 6, y + 5, P.Iron[1]); k.Rect(x + 1, y + 1, x + 5, y + 4, f % 2 == 0 ? P.Glow[2] : P.Water[1]);
                k.VLine(x + 3, y + 1, y + 4, P.Iron[1]);
            }
        k.Rect(2, top, 62, top + 2, Concrete[3]);
        k.Rect(44, top + 3, 54, top + 10, P.Wood[1]); k.HLine(44, 54, top + 10, P.Wood[2]);   // water tank
        k.VLine(46, top + 3, top + 6, P.Iron[1]); k.VLine(52, top + 3, top + 6, P.Iron[1]);
        if (k.Level >= 2) for (int f = 2; f < floors; f += 2) k.HLine(6, 58, 5 + f * 9, P.Iron[2]);   // balcony rails
        k.Finish();
    }

    private static void PxCentralBank(K k)
    {
        // An art-deco bank: a stepped stone tower, tall fluted piers, gilded bands and a clock.
        k.Rect(2, 2, 62, 4, Concrete[2]);
        k.Wall(6, 5, 58, 30, K.Mat.Marble);
        for (int i = 0; i < 5; i++) k.Rect(10 + i * 10, 6, 12 + i * 10, 28, P.Marble[3]);
        k.Door(28, 5, 8, 12);
        k.HLine(6, 58, 30, P.Gold[2]);
        k.Wall(16, 31, 48, 42, K.Mat.Marble);
        k.HLine(16, 48, 42, P.Gold[2]);
        k.Wall(24, 43, 40, 52, K.Mat.Marble);
        for (int i = 0; i < 3; i++) k.VLine(28 + i * 4, 44, 52, P.Marble[1]);
        k.Ellipse(32, 36, 3, 3, new[] { P.Gold[1], P.Linen[2], P.Linen[3], P.White });
        float a = k.T * Mathf.PI * 2f;
        k.Line(32, 36, 32 + Mathf.Cos(a) * 2, 36 + Mathf.Sin(a) * 2, P.Coal[1]);
        for (int i = 0; i < 2 + k.Level; i++) k.HLine(46 + i * 4, 49 + i * 4, 3, P.Gold[2]);
        if (k.Level >= 1) k.Banner(0, 2, 30);
        k.Finish();
    }

    // ---------- Industry ----------

    private static void PxOilWell(K k)
    {
        // A nodding-donkey pump jack over a seep of oil, a little storage tank beside it.
        k.Ground(2, 2, 62, 16, P.Dirt);
        k.Ellipse(20, 6, 10, 3, new[] { P.Coal[0], P.Coal[0], P.Coal[1], P.Coal[2] });
        float nod = k.Wave();
        // the A-frame and the walking beam
        k.Line(22, 4, 28, 24, P.Iron[2], 2); k.Line(34, 4, 28, 24, P.Iron[1], 2);
        Vector2 pivot = new Vector2(28, 25);
        Vector2 head = pivot + new Vector2(-12, nod * 4), tail = pivot + new Vector2(10, -nod * 4);
        k.Line(head.x, head.y, tail.x, tail.y, P.Olive[2], 3);
        k.Ellipse(head.x - 1, head.y - 1, 3, 4, P.Olive);            // the horse's head
        k.VLine((int)head.x - 2, 6, (int)head.y - 3, P.Iron[3]);     // the polished rod into the well
        k.Ellipse(tail.x + 2, tail.y - 3, 4, 4, P.Iron);              // counterweight
        k.Rect(14, 4, 20, 7, P.Iron[1]);                              // the wellhead
        // a tank of crude
        k.Rect(44, 4, 58, 20, P.Coal[2]); k.Ellipse(51, 20, 7, 2, P.Coal);
        k.HLine(44, 58, 12, P.Red[2]);
        for (int i = 0; i < k.Level; i++) k.Barrel(2 + i * 7, 2);
        k.Finish();
    }

    private static void PxRefinery(K k)
    {
        // Tall distillation columns, a tangle of pipes, round fuel tanks and a burning flare stack.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Concrete);
        foreach (var (x, h) in new[] { (15, 76), (33, 64) })
        {
            k.Tank(x, 10, 7, h - 10, P.Steel);
            for (int y = 24; y < h - 4; y += 14) { k.HLine(x - 10, x + 10, y, P.Iron[2]); k.HLine(x - 10, x + 10, y + 3, P.Iron[1]); k.VLine(x - 10, y, y + 3, P.Iron[1]); k.VLine(x + 10, y, y + 3, P.Iron[1]); }
        }
        k.Pipe(22, 44, 26, 44, P.Iron); k.Pipe(40, 36, 60, 36, P.Iron); k.Pipe(60, 36, 60, 28, P.Iron); k.Pipe(33, 68, 33, 74, P.Iron); k.Pipe(33, 74, 58, 74, P.Iron); k.Pipe(58, 74, 58, 36, P.Iron);
        for (int i = 0; i < 2 + Mathf.Min(k.Level, 1); i++) { int x = 50 + i * 15; k.Tank(x, 8 + (i % 2) * 3, 7, 16, P.Chrome); k.HLine(x - 7, x + 7, 17 + (i % 2) * 3, P.Red[2]); }
        k.VLine(87, 24, 70, P.Iron[2]); k.VLine(88, 24, 70, P.Iron[1]); k.Line(83, 24, 87, 46, P.Iron[1]); k.Line(92, 24, 88, 46, P.Iron[1]);
        k.Fire(83, 71, 10, 9 + k.Frame % 2 * 3);
        for (int i = 0; i < k.Level; i++) k.Barrel(8 + i * 7, 5);
        if (k.Level >= 2) k.Banner(2, 40, 22);
        k.Finish();
        k.Smoke(88, 84, 0.6f, 120);
    }

    private static void PxSteelMill(K k)
    {
        // A great steel mill: a long corrugated shed, a row of tall stacks, a ladle car of molten steel on rails.
        k.Ground(2, 2, 94, 70, P.Dirt);
        k.Paving(5, 4, 91, 16, Concrete);
        Corrugated(k, 6, 16, 72, 44); k.Shade(6, 16, 72, 44);
        k.Sawtooth(6, 72, 44, 14, 22, P.Iron, P.Water);
        int stacks = 3 + Mathf.Min(k.Level, 1);
        for (int i = 0; i < stacks; i++) k.Stack(12 + i * 15, 56, 7, 20 + i * 3, SootBrick);
        k.Door(28, 16, 20, 22, open: true);
        float glow = 0.5f + 0.5f * k.Wave();
        k.Rect(31, 16, 45, 30, glow > 0.5f ? P.Glow[2] : P.Fire[2]); k.Rect(34, 16, 42, 22, P.Glow[3]);
        k.Window(10, 26, 10, 8); k.Window(56, 26, 10, 8);
        k.Rails(5, 92, 5);
        k.Rect(70, 9, 90, 13, P.Iron[1]); k.Ellipse(74, 9, 2.6f, 2.6f, P.Coal); k.Ellipse(86, 9, 2.6f, 2.6f, P.Coal);
        k.Ellipse(80, 20, 9, 8, P.Iron); k.Ellipse(80, 27, 7, 2.4f, P.Fire); k.Px(80 + k.Frame % 3, 30, P.Glow[3]);
        if (k.Level >= 2) k.Lamp(92, 24, 16, P.Glow[3]);
        if (k.Level >= 3) k.HLine(6, 72, 45, P.Gold[2]);
        k.Finish();
        for (int i = 0; i < 3; i++) k.Smoke(15 + i * 15, 80 + i * 3, 0.9f, 150);
    }

    private static void PxFactory(K k)
    {
        // An assembly-line factory: a long sawtooth shed with big steel windows, a water tower and a stack.
        k.Ground(2, 2, 94, 40, P.Dirt);
        GeorgianWall(k, 6, 8, 80, 30);
        SawtoothRoof(k, 6, 80, 30, 6, 8);
        for (int i = 0; i < 5; i++)
        {
            int x = 10 + i * 14;
            k.Rect(x, 14, x + 9, 24, P.Iron[1]); k.Rect(x + 1, 15, x + 8, 23, P.Water[1]);
            k.HLine(x + 1, x + 8, 19, P.Iron[1]); k.VLine(x + 4, 15, 23, P.Iron[1]);
        }
        k.Door(38, 9, 10, 10, open: true);
        Cog(k, 43, 13, 3, k.Frame, P.Iron);
        k.Chimney(84, 30, 6, 30, SootBrick);
        for (int i = 0; i < 2 + k.Level; i++) k.Crate(2 + i * 8, 2);
        if (k.Level >= 2) k.Banner(92, 4, 22);
        k.Finish();
        k.Smoke(87, 66, 0.9f, 150);
    }

    // ---------- Military ----------

    private static void PxInfantryBarracks(K k)
    {
        // Two storeys of brick barracks with a flagpole, a sandbagged firing step and rifles stacked by the door.
        k.Ground(2, 2, 94, 68, P.Dirt);
        k.Paving(5, 4, 91, 18, Concrete);
        GeorgianWall(k, 6, 18, 74, 52); k.Shade(6, 18, 74, 52);
        k.HLine(6, 74, 35, Concrete[3]); k.HLine(6, 74, 34, Concrete[1]);
        k.Rect(6, 18, 74, 20, Concrete[2]);
        for (int i = 0; i < 5; i++)
        {
            int x = 10 + i * 13;
            k.Window(x, 40, 7, 8);
            if (i != 2) k.Window(x, 24, 7, 8);
        }
        k.Door(35, 19, 9, 13, arched: true);
        k.Roof(3, 77, 52, 16, K.RoofType.Slate, 12);
        k.Chimney(16, 62, 6, 12, SootBrick); k.Chimney(58, 62, 6, 12, SootBrick);
        Sandbags(k, 56, 92, 7, 2);
        for (int i = 0; i < 2 + k.Level; i++) { int x = 10 + i * 6; k.Line(x, 5, x + 2, 15, P.Wood[1], 1); k.Px(x + 2, 16, P.Steel[3]); }
        k.VLine(86, 16, 70, P.Iron[2]); k.Banner(86, 60, 10);
        if (k.Level >= 2) k.Lamp(46, 5, 9, P.Glow[3]);
        if (k.Level >= 3) k.HLine(6, 74, 52, P.Gold[2]);
        k.Finish();
    }

    private static void PxMachineGunSchool(K k)
    {
        // A concrete blockhouse behind marked lanes of steel targets, and a machine gun firing over sandbags.
        k.Ground(2, 2, 94, 80, P.Dirt);
        ConcreteBlock(k, 10, 56, 86, 72); k.Mass(10, 56, 86, 72, 14, Concrete);
        k.Door(43, 56, 10, 12);
        foreach (int wx in new[] { 17, 29, 60, 72 }) { k.Rect(wx, 63, wx + 8, 66, P.Coal[1]); k.HLine(wx, wx + 8, 67, Concrete[3]); }
        k.Backstop(10, 86, 40, 12, P.Khaki);
        int n = 3 + Mathf.Min(k.Level, 1);
        for (int i = 0; i < n; i++) { int x = 13 + i * 22; k.VLine(x + 4, 30, 36, P.Iron[1]); k.Rect(x, 36, x + 8, 48, P.Iron[2]); k.HLine(x, x + 8, 48, P.Iron[3]); k.Ellipse(x + 4, 42, 3, 3, P.Red); k.Px(x + 4, 42, P.White); }
        for (int i = 0; i <= 4; i++) k.LaneRail(5 + i * 21, 17, 34, P.Iron);
        Sandbags(k, 6, 90, 8, 3);
        k.Line(42, 20, 56, 21, P.Iron[0], 3); k.Line(45, 20, 41, 14, P.Iron[2]); k.Line(45, 20, 49, 14, P.Iron[2]); k.Ellipse(44, 21, 3, 2.4f, P.Olive);
        if (k.Frame % 2 == 0) { k.Ellipse(60, 21, 3, 2, new[] { P.Glow[2], P.Glow[3], P.White, P.White }); }
        if (k.Level >= 1) k.Banner(2, 20, 26);
        if (k.Level >= 2) k.Banner(92, 40, 24);
        if (k.Level >= 3) k.HLine(10, 86, 73, P.Gold[2]);
        k.Finish();
    }

    private static void PxMotorPool(K k)
    {
        // A corrugated garage with a barrel roof, two bays with armoured cars, oil drums and a fuel pump.
        k.Ground(2, 2, 94, 68, P.Dirt);
        k.Paving(5, 4, 91, 18, Concrete);
        for (int x = 6; x <= 68; x++)
        {
            float u = (x - 37) / 31f; int top = 44 + Mathf.RoundToInt(Mathf.Sqrt(Mathf.Max(0f, 1f - u * u)) * 20f);
            for (int y = 45; y <= top; y++) k.Px(x, y, y == top ? P.Iron[3] : (x - 6) % 4 == 0 ? P.Iron[0] : u < -0.3f ? P.Iron[2] : P.Iron[1]);
        }
        Corrugated(k, 6, 18, 68, 44, P.Olive); k.Shade(6, 18, 68, 44);
        k.HLine(6, 68, 45, P.Iron[3]);
        k.Ellipse(37, 53, 5, 5, P.Iron); k.Ellipse(37, 53, 3, 3, P.Water);
        foreach (int bx in new[] { 10, 40 })
        {
            k.Rect(bx, 18, bx + 24, 37, P.Coal[1]); k.HLine(bx - 1, bx + 25, 38, P.Iron[2]);
            k.Rect(bx + 3, 21, bx + 21, 28, P.Olive[2]); k.HLine(bx + 3, bx + 21, 28, P.Olive[3]);
            k.Rect(bx + 7, 29, bx + 17, 33, P.Olive[1]); k.Px(bx + 5, 24, P.Glow[3]); k.Px(bx + 19, 24, P.Glow[3]);
            k.Ellipse(bx + 6, 20, 3, 3, P.Coal); k.Ellipse(bx + 18, 20, 3, 3, P.Coal);
        }
        k.Tank(80, 24, 8, 20, P.Olive); k.HLine(73, 87, 34, P.Gold[2]);
        k.Rect(80, 6, 88, 22, P.Red[2]); k.VLine(80, 6, 22, P.Red[3]); k.Rect(82, 15, 86, 19, P.White); k.Ellipse(84, 23, 3, 2, P.Red);
        for (int i = 0; i < 2 + k.Level; i++) { k.Barrel(52 + i * 7, 5); k.Px(54 + i * 7, 9, P.Red[2]); }
        for (int i = 0; i < 3; i++) { k.Ellipse(14, 6 + i * 4, 6, 2.4f, P.Coal); k.HLine(12, 16, 7 + i * 4, P.Iron[1]); }
        if (k.Level >= 1) k.Banner(3, 18, 28);
        if (k.Level >= 2) k.Lamp(28, 5, 9, P.Glow[3]);
        if (k.Level >= 3) k.HLine(6, 68, 44, P.Gold[2]);
        k.Finish();
    }

    private static void PxFieldHospital(K k)
    {
        // Canvas ward tents with red crosses, a concrete treatment hut and an ambulance.
        k.Ground(4, 2, 92, 30, P.Dirt);
        for (int i = 0; i < 2; i++)
        {
            int cxT = 20 + i * 30;
            k.Tent(cxT, 4, 13, 18, P.Khaki);
            k.Rect(cxT - 2, 12, cxT + 2, 14, P.White); k.Rect(cxT - 1, 10, cxT + 1, 16, P.White);
            k.Rect(cxT - 1, 12, cxT + 1, 14, P.Red[2]); k.Rect(cxT, 11, cxT, 15, P.Red[2]);
        }
        ConcreteBlock(k, 66, 4, 90, 22);
        k.Rect(76, 22, 80, 26, P.White); k.Rect(77, 23, 79, 25, P.Red[2]);
        for (int i = 0; i < 1 + k.Level; i++) k.Rect(6 + i * 9, 3, 12 + i * 9, 5, P.Linen[3]);
        k.Finish();
    }

    private static void PxPillbox(K k)
    {
        // A squat concrete pillbox with a firing slit; the machine gun inside swings to meet the raiders.
        k.Ground(4, 2, 60, 8);
        for (int y = 2; y < 24; y++)
        {
            int inset = (y - 2) / 4;
            for (int x = 6 + inset; x <= 58 - inset; x++)
                k.Px(x, y, ((x * 7 + y * 3) % 29 == 0) ? Concrete[1] : y > 21 ? Concrete[3] : x < 12 + inset ? Concrete[3] : Concrete[2]);
        }
        k.Rect(12, 24, 52, 26, Concrete[3]);
        Sandbags(k, 8, 56, 26, 1);
        k.Rect(34, 12, 50, 16, P.Coal[0]);
        k.Line(46, 14, 58, 14, P.Iron[1], 2);   // the gun's barrel out of the slit
        if (k.Frame % 2 == 0) { k.Px(60, 14, P.Glow[3]); k.Px(61, 15, P.White); }
        k.Door(14, 3, 7, 9);
        if (k.Level >= 1) k.Banner(2, 2, 22);
        if (k.Level >= 2) for (int x = 8; x < 56; x += 3) k.Px(x, 30 + (x % 2), P.Iron[1]);   // barbed wire
        k.Finish();
    }

    private static void PxTankFactory(K k)
    {
        // A huge assembly hall; a finished tank rolls out of its doors onto a ramp.
        k.Ground(2, 2, 94, 40, P.Dirt);
        Corrugated(k, 4, 8, 68, 38);
        SawtoothRoof(k, 4, 68, 38, 4, 8);
        k.Rect(18, 9, 54, 30, P.Coal[1]);
        k.Rect(24, 12, 50, 20, P.Olive[2]); k.Rect(32, 20, 42, 24, P.Olive[3]); k.Line(42, 22, 56, 22, P.Olive[1], 2);   // a tank inside
        k.Rect(24, 9, 50, 12, P.Coal[2]);
        k.Rails(56, 94, 2);
        k.Chimney(74, 42, 6, 24, SootBrick);
        Cog(k, 82, 18, 6, k.Frame, P.Iron);
        if (k.Level >= 2) k.Banner(2, 4, 24);
        k.Finish();
        k.Smoke(77, 70, 1.0f, 160);
        if (k.Frame % 2 == 1) { k.Px(48, 26, P.Glow[3]); k.Px(49, 27, P.White); }
    }

    private static void PxWalkerWorks(K k)
    {
        // A tall gantry shed with a walker standing half-assembled inside, a crane over it, aether lamps.
        k.Ground(4, 2, 60, 12, P.Dirt);
        Corrugated(k, 8, 2, 56, 40, P.Olive);
        k.Rect(6, 40, 58, 42, P.Iron[2]);
        k.Rect(20, 3, 44, 36, P.Coal[1]);
        // the walker: two bent legs and a cockpit
        k.Line(28, 4, 30, 14, P.Olive[2], 2); k.Line(30, 14, 28, 22, P.Olive[2], 3);
        k.Line(36, 4, 34, 14, P.Olive[1], 2); k.Line(34, 14, 36, 22, P.Olive[1], 3);
        k.Rect(25, 22, 39, 30, P.Olive[2]); k.HLine(25, 39, 30, P.Olive[3]); k.Px(28, 27, P.Glow[3]);
        // the crane hook swaying above it
        int sway = Mathf.RoundToInt(k.Wave());
        k.HLine(14, 50, 38, P.Iron[2]);
        k.VLine(32 + sway, 31, 37, P.Iron[3]);
        k.Ellipse(14, 46, 2.5f, 2.5f, P.Aether); k.Ellipse(50, 46, 2.5f, 2.5f, P.Aether);
        k.VLine(14, 42, 44, P.Bronze[2]); k.VLine(50, 42, 44, P.Bronze[2]);
        for (int i = 0; i < 1 + k.Level; i++) k.Crate(2 + i * 8, 2);
        if (k.Level >= 2) k.Banner(58, 2, 20);
        k.Finish();
        if (k.Frame % 2 == 1) { k.Px(38, 25, P.Glow[3]); k.Px(39, 26, P.White); }   // welding
    }
}
