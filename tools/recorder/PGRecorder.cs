// PGRecorder - records what a keyboard input program (e.g. Power Ge'ez Typewriter mode)
// produces for each key sequence. It types every test sequence into its own text box
// using simulated keystrokes, then logs the resulting characters and fonts.
//
// Build (32-bit, so 32-bit keyboard hooks can reach it):
//   C:\Windows\Microsoft.NET\Framework\v4.0.30319\csc.exe /platform:x86 /target:winexe
//      /out:PGRecorder.exe PGRecorder.cs
//
// Test file format: one test per line, tokens separated by spaces.
//   A token is one ASCII character exactly as typed on a US keyboard (e.g. a, A, ;, "),
//   or {CAPS} (toggle Caps Lock), {SP} (space), {BS} (backspace). Lines starting with # are ignored.
// Output: <testfile>.results.tsv next to the test file.

using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;
using System.Windows.Forms;

// Text Services Framework: lets the recorder switch its own window to one exact input method
// (e.g. the Keyman keyboard), so Windows' own Amharic IME cannot also process the keys.
[ComImport, Guid("71C6E74C-0F28-11D8-A82A-00065B84435C"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
interface ITfInputProcessorProfileMgr
{
    [PreserveSig] int ActivateProfile(uint dwProfileType, ushort langid, ref Guid clsid, ref Guid guidProfile, IntPtr hkl, uint dwFlags);
}

class PGRecorder : Form
{
    static int ActivateTip(ushort langid, Guid clsid, Guid profile, uint flags)
    {
        var t = Type.GetTypeFromCLSID(new Guid("33C53A50-F456-4884-B049-85FD643ECFED"));   // CLSID_TF_InputProcessorProfiles
        var mgr = (ITfInputProcessorProfileMgr)Activator.CreateInstance(t);
        return mgr.ActivateProfile(1 /* TF_PROFILETYPE_INPUTPROCESSOR */, langid, ref clsid, ref profile, IntPtr.Zero,
                                   flags /* e.g. 0x10000000 TF_IPPMF_FORPROCESS */);
    }

    [DllImport("user32.dll")] static extern short VkKeyScan(char ch);
    [DllImport("user32.dll")] static extern uint MapVirtualKey(uint code, uint mapType);
    [DllImport("user32.dll")] static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
    [DllImport("user32.dll")] static extern short GetKeyState(int vk);
    [DllImport("user32.dll")] static extern IntPtr GetForegroundWindow();

    const byte VK_SHIFT = 0x10, VK_CAPITAL = 0x14, VK_SPACE = 0x20, VK_BACK = 0x08;
    const uint KEYUP = 0x0002;

    RichTextBox box = new RichTextBox();
    ComboBox fontPick = new ComboBox();
    TextBox fileBox = new TextBox();
    Button start = new Button();
    Label status = new Label();
    volatile bool stop;
    InputLanguage wantLang;
    string wantTip;
    string tipResult = "";

    [STAThread]
    static void Main(string[] args)
    {
        Application.EnableVisualStyles();
        var form = new PGRecorder();
        if (args.Length >= 1) form.fileBox.Text = args[0];
        if (args.Length >= 3) { if (!form.fontPick.Items.Contains(args[2])) form.fontPick.Items.Add(args[2]); form.fontPick.Text = args[2]; }
        if (args.Length >= 4)   // input language to switch this window to, e.g. "am" for the Keyman keyboard
            foreach (InputLanguage il in InputLanguage.InstalledInputLanguages)
                if (il.Culture.Name == args[3] || il.Culture.TwoLetterISOLanguageName == args[3]) form.wantLang = il;
        if (args.Length >= 5) form.wantTip = args[4];   // exact input method: "045E:{clsid}:{profile}"
        if (args.Length >= 2 && args[1] == "--auto")   // run immediately and close when finished
            form.Shown += (s, e) => { form.Activate(); form.Run(); form.Close(); };
        Application.Run(form);
    }

    PGRecorder()
    {
        Text = "Power Ge'ez key recorder";
        Width = 760; Height = 520;
        var top = new FlowLayoutPanel { Dock = DockStyle.Top, Height = 64, Padding = new Padding(6) };
        top.Controls.Add(new Label { Text = "Test file:", AutoSize = true, Margin = new Padding(3, 8, 3, 3) });
        fileBox.Width = 330;
        fileBox.Text = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "tests-single.txt");
        top.Controls.Add(fileBox);
        top.Controls.Add(new Label { Text = "Font:", AutoSize = true, Margin = new Padding(3, 8, 3, 3) });
        fontPick.Width = 170;
        foreach (var f in new[] { "Ge'ez-1", "Ge'ez-2", "Ge'ez-3", "Ge'ez-1 Numbers", "Power Geez Unicode1", "Nyala" }) fontPick.Items.Add(f);
        fontPick.SelectedIndex = 0;
        fontPick.SelectedIndexChanged += (s, e) => box.Font = new Font(fontPick.Text, 20);
        top.Controls.Add(fontPick);
        start.Text = "Start"; start.Click += (s, e) => Run();
        top.Controls.Add(start);
        status.AutoSize = true;
        status.Text = "Start Power Ge'ez in Typewriter mode, then press Start. Press Esc to stop.";
        top.Controls.Add(status);
        box.Dock = DockStyle.Fill;
        box.Font = new Font(fontPick.Text, 20);
        Controls.Add(box);
        Controls.Add(top);
        KeyPreview = true;
        KeyDown += (s, e) => { if (e.KeyCode == Keys.Escape) stop = true; };
    }

    void Press(byte vk, bool shift)
    {
        if (shift) keybd_event(VK_SHIFT, (byte)MapVirtualKey(VK_SHIFT, 0), 0, UIntPtr.Zero);
        byte sc = (byte)MapVirtualKey(vk, 0);
        keybd_event(vk, sc, 0, UIntPtr.Zero);
        keybd_event(vk, sc, KEYUP, UIntPtr.Zero);
        if (shift) keybd_event(VK_SHIFT, (byte)MapVirtualKey(VK_SHIFT, 0), KEYUP, UIntPtr.Zero);
        Pump(60);
    }

    void Pump(int ms)
    {
        var until = DateTime.Now.AddMilliseconds(ms);
        while (DateTime.Now < until) { Application.DoEvents(); Thread.Sleep(5); }
    }

    bool CapsOn() { return (GetKeyState(VK_CAPITAL) & 1) != 0; }

    void Token(string t)
    {
        if (t == "{CAPS}") { Press(VK_CAPITAL, false); return; }
        if (t == "{SP}") { Press(VK_SPACE, false); return; }
        if (t == "{BS}") { Press(VK_BACK, false); return; }
        if (t.Length != 1) throw new Exception("Bad token: " + t);
        short r = VkKeyScan(t[0]);
        if (r == -1) throw new Exception("No US key for: " + t);
        Press((byte)(r & 0xFF), (r & 0x100) != 0);
    }

    string Describe()
    {
        // Returns: hex code points | font of each character run
        var cps = new StringBuilder();
        var runs = new StringBuilder();
        string text = box.Text;
        string lastFont = null; int runLen = 0;
        for (int i = 0; i < text.Length; i++)
        {
            if (cps.Length > 0) cps.Append(' ');
            cps.Append(((int)text[i]).ToString("X4"));
            box.Select(i, 1);
            string fn = box.SelectionFont != null ? box.SelectionFont.Name : "?";
            if (fn != lastFont) { if (lastFont != null) runs.Append(lastFont + "x" + runLen + ";"); lastFont = fn; runLen = 0; }
            runLen++;
        }
        if (lastFont != null) runs.Append(lastFont + "x" + runLen + ";");
        box.Select(box.TextLength, 0);   // put the caret back at the end so the next key does not overwrite a selection
        return cps + "\t" + runs;
    }

    void Run()
    {
        string path = fileBox.Text.Trim();
        if (!File.Exists(path)) { status.Text = "Test file not found."; return; }
        var tests = new List<string>();
        foreach (var line in File.ReadAllLines(path, Encoding.UTF8))
            if (line.Trim().Length > 0 && !line.StartsWith("# ")) tests.Add(line.Trim());
        string outPath = path + ".results.tsv";
        start.Enabled = false; stop = false;
        for (int s = 3; s > 0; s--) { status.Text = "Starting in " + s + "... do not touch the keyboard"; Pump(1000); }
        box.Focus();
        if (wantLang != null) { InputLanguage.CurrentInputLanguage = wantLang; Pump(500); }
        if (wantTip != null)
        {
            var parts = wantTip.Split(':');   // langid(hex):clsid:profile
            uint flags = parts.Length > 3 ? Convert.ToUInt32(parts[3], 16) : 0x10000000u;
            int hr = ActivateTip(Convert.ToUInt16(parts[0], 16), new Guid(parts[1]), new Guid(parts[2]), flags);
            status.Text = "ActivateProfile hr=0x" + hr.ToString("X8"); tipResult = status.Text; Pump(700);
        }
        if (CapsOn()) Press(VK_CAPITAL, false);
        using (var w = new StreamWriter(outPath, false, new UTF8Encoding(true)))
        {
            w.WriteLine("test\tcodepoints\tfont_runs\ttext\tcodepoints_after_space\tfont_runs_after_space");
            if (tipResult != "") w.WriteLine("# " + tipResult + " ; active layout " + InputLanguage.CurrentInputLanguage.Culture.Name + " " + InputLanguage.CurrentInputLanguage.LayoutName);
            int n = 0;
            foreach (var test in tests)
            {
                if (stop) break;
                if (GetForegroundWindow() != Handle) { Activate(); Pump(300); }
                if (GetForegroundWindow() != Handle) { stop = true; status.Text = "Another window took focus - stopped so no keys go elsewhere."; break; }
                n++;
                status.Text = n + "/" + tests.Count + ": " + test;
                box.Clear(); box.Font = new Font(fontPick.Text, 20); box.Focus(); Pump(80);
                Press(0x23, false);   // End key: makes keyboard programs (e.g. Keyman) forget the previous test's text
                Pump(80);
                foreach (var tok in test.Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries)) Token(tok);
                Pump(200);
                string before = Describe();
                string text = box.Text;
                Press(VK_SPACE, false);   // a space flushes any pending dead-key/vowel-mark state
                Pump(150);
                string after = Describe();
                if (CapsOn()) Press(VK_CAPITAL, false);   // reset Caps Lock between tests
                w.WriteLine(test + "\t" + before + "\t" + text.Replace("\t", " ") + "\t" + after);
                w.Flush();
            }
        }
        status.Text = (stop ? "Stopped. " : "Done. ") + "Saved: " + outPath;
        start.Enabled = true;
    }
}
