namespace FieldNotes;

public partial class App : System.Windows.Application
{
    protected override void OnStartup(System.Windows.StartupEventArgs e)
    {
        base.OnStartup(e);
        var window = new MainWindow();
        window.Show();
        if (e.Args.Length != 2 || e.Args[0] != "--preview") return;
        SavePreview();
        async void SavePreview()
        {
            await System.Threading.Tasks.Task.Delay(900);
            var image = new System.Windows.Media.Imaging.RenderTargetBitmap(
                (int)window.ActualWidth, (int)window.ActualHeight, 96, 96,
                System.Windows.Media.PixelFormats.Pbgra32);
            image.Render(window);
            var png = new System.Windows.Media.Imaging.PngBitmapEncoder();
            png.Frames.Add(System.Windows.Media.Imaging.BitmapFrame.Create(image));
            using var file = System.IO.File.Create(e.Args[1]);
            png.Save(file);
            Shutdown();
        }
    }
}
