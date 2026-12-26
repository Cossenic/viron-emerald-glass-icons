// Loads a theme through Qt's icon-theme engine and checks that names resolve to real pixels.
// usage: themetest <base-dir-containing-theme> <ThemeName>   (names on stdin)
#include <QGuiApplication>
#include <QIcon>
#include <QImage>
#include <QTextStream>
#include <cstdio>
int main(int argc, char** argv) {
    qputenv("QT_QPA_PLATFORM", "offscreen");
    QGuiApplication app(argc, argv);
    QIcon::setThemeSearchPaths(QString(argv[1]).split(":"));
    QIcon::setFallbackSearchPaths({});
    QIcon::setThemeName(argv[2]);
    QTextStream in(stdin);
    int ok = 0, bad = 0, blank = 0;
    int sizes[] = {16, 22, 48, 256};
    while (!in.atEnd()) {
        QString n = in.readLine().trimmed();
        if (n.isEmpty()) continue;
        QIcon ic = QIcon::fromTheme(n);
        bool good = !ic.isNull();
        bool visible = true;
        if (good) {
            for (int s : sizes) {
                QImage im = ic.pixmap(s, s).toImage();
                if (im.isNull()) { visible = false; break; }
                bool any = false;
                for (int y = 0; y < im.height() && !any; ++y)
                    for (int x = 0; x < im.width(); ++x)
                        if (qAlpha(im.pixel(x, y)) > 40) { any = true; break; }
                if (!any) { visible = false; break; }
            }
        }
        if (!good) { ++bad; printf("MISSING %s\n", qPrintable(n)); }
        else if (!visible) { ++blank; printf("BLANK   %s\n", qPrintable(n)); }
        else ++ok;
    }
    printf("RESULT ok=%d missing=%d blank=%d\n", ok, bad, blank);
    return (bad || blank) ? 1 : 0;
}
