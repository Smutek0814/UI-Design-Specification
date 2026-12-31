using System.Diagnostics;
using System.IO;
using System.Windows;
using Microsoft.Web.WebView2.Core;

namespace Kinetic;

public partial class MainWindow : Window
{
    private WindowState previous;

    public MainWindow() => InitializeComponent();

    private async void Start(object sender, RoutedEventArgs e)
    {
        try
        {
            var site = Path.Combine(AppContext.BaseDirectory, "Site");
            if (!File.Exists(Path.Combine(site, "index.html")))
                throw new FileNotFoundException("展厅资源缺失，请重新构建网页。");
            var local = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
            var environment = await CoreWebView2Environment.CreateAsync(null, Path.Combine(local, "Kinetic", "Browser"));
            await Browser.EnsureCoreWebView2Async(environment);
            var web = Browser.CoreWebView2;
            web.SetVirtualHostNameToFolderMapping("kinetic.example", site, CoreWebView2HostResourceAccessKind.Deny);
            web.NewWindowRequested += (_, request) =>
            {
                request.Handled = true;
                if (Uri.TryCreate(request.Uri, UriKind.Absolute, out var uri) && uri.Scheme == "https")
                    Process.Start(new ProcessStartInfo(uri.AbsoluteUri) { UseShellExecute = true });
            };
            web.ContainsFullScreenElementChanged += (_, _) =>
            {
                if (web.ContainsFullScreenElement)
                {
                    previous = WindowState;
                    WindowState = WindowState.Normal;
                    WindowStyle = WindowStyle.None;
                    WindowState = WindowState.Maximized;
                }
                else
                {
                    WindowStyle = WindowStyle.SingleBorderWindow;
                    WindowState = previous;
                }
            };
            web.Navigate("https://kinetic.example/index.html");
        }
        catch (Exception error)
        {
            MessageBox.Show(this, error.Message, "展厅启动失败");
            Close();
        }
    }
}
