using System.IO;
using System.Windows;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Windows.Threading;
using System.Windows.Automation;

namespace FieldNotes;

public partial class MainWindow : Wpf.Ui.Controls.FluentWindow
{
    private static readonly string[] Tracks = ["落日回声", "蓝色潮汐", "风吹过花园"];
    private static readonly string[] Genres = ["电子", "梦幻流行", "爵士"];
    private static readonly string[] Titles = ["Afterglow", "Tides", "Magnolia"];
    private static readonly string[] Colors = ["#B94419","#164E93","#5F752C"];
    private readonly BitmapImage[] images = Enumerable.Range(0, 3)
        .Select(i => new BitmapImage(Asset(i, "jpg"))).ToArray();
    private readonly MediaPlayer audio = new();
    private readonly DispatcherTimer clock = new() { Interval = TimeSpan.FromMilliseconds(150) };
    private int index;
    private bool playing;
    private bool updating;

    private static Uri Asset(int id, string ext) =>
        new(Path.Combine(AppContext.BaseDirectory, "media", $"{id}.{ext}"));

    public MainWindow()
    {
        InitializeComponent();
        audio.MediaOpened += (_, _) => {
            if (!audio.NaturalDuration.HasTimeSpan) return;
            Progress.Maximum = audio.NaturalDuration.TimeSpan.TotalSeconds;
            Duration.Text = audio.NaturalDuration.TimeSpan.ToString(@"m\:ss");
            Progress.IsEnabled = true;
        };
        audio.MediaEnded += (_, _) => LoadSong(index + 1);
        audio.MediaFailed += (_, _) => {
            SetPlay(false);
            Duration.Text = "无法播放此音频";
        };
        clock.Tick += (_, _) => {
            if (Progress.IsMouseCaptureWithin) return;
            updating = true;
            Progress.Value = audio.Position.TotalSeconds;
            updating = false;
        };
        Closed += (_, _) => { clock.Stop(); audio.Close(); };
        LoadSong(0, false);
    }

    private void SetPlay(bool active)
    {
        playing = active;
        if (active) { audio.Play(); clock.Start(); }
        else { audio.Pause(); clock.Stop(); }
        PlayButton.Content = active ? "\uE769" : "\uE768";
        AutomationProperties.SetName(PlayButton, active ? "暂停" : "播放");
    }

    private void LoadSong(int next, bool start = true)
    {
        index = (next + Tracks.Length) % Tracks.Length;
        Cover.Source = images[index];
        Tint.Color = (Color)ColorConverter.ConvertFromString(Colors[index]);
        Song.Text = Tracks[index];
        Genre.Text = Titles[index] + "   ·   " + Genres[index];
        Queue.ItemsSource = Tracks.Select((title, i) => new {
            Art = images[i], Label = title, Style = Genres[i], Id = i,
            Selection = i == index ? "#33FFFFFF" : "Transparent"
        }).ToList();
        Progress.IsEnabled = false;
        Progress.Value = 0;
        Elapsed.Text = "0:00";
        Duration.Text = "–:––";
        audio.Open(Asset(index, "mp3"));
        SetPlay(start);
    }

    private void Move(object sender, RoutedPropertyChangedEventArgs<double> args)
    {
        var time = TimeSpan.FromSeconds(args.NewValue);
        Elapsed.Text = time.ToString(@"m\:ss");
        if (!updating && Progress.IsEnabled) audio.Position = time;
    }

    private void Choose(object sender, RoutedEventArgs e) {
        var item = ((FrameworkElement)sender).DataContext;
        LoadSong(Queue.Items.IndexOf(item));
        PlayButton.Focus();
    }
    private void Previous(object sender, RoutedEventArgs e) => LoadSong(index - 1);
    private void Next(object sender, RoutedEventArgs e) => LoadSong(index + 1);
    private void Toggle(object sender, RoutedEventArgs e) => SetPlay(!playing);

    private void OnKey(object sender, KeyEventArgs e)
    {
        if (e.Key == Key.Space && Keyboard.FocusedElement is not System.Windows.Controls.Button) {
            SetPlay(!playing);
            e.Handled = true;
        }
    }
}
