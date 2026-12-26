// Batch SVG -> PNG renderer using Qt's own SVG engine (the same one Plasma/KIconLoader uses).
// stdin lines:  <in.svg>\t<out.png>\t<size>[\t<background #rrggbb>]
#include <QGuiApplication>
#include <QSvgRenderer>
#include <QImage>
#include <QPainter>
#include <QTextStream>
#include <QFile>
int main(int argc, char** argv) {
    qputenv("QT_QPA_PLATFORM", "offscreen");
    QGuiApplication app(argc, argv);
    QTextStream in(stdin);
    int failed = 0;
    while (!in.atEnd()) {
        QString line = in.readLine();
        if (line.trimmed().isEmpty()) continue;
        QStringList f = line.split('\t');
        if (f.size() < 3) { ++failed; continue; }
        int size = f[2].toInt();
        QSvgRenderer r(f[0]);
        if (!r.isValid()) { fprintf(stderr, "INVALID %s\n", qPrintable(f[0])); ++failed; continue; }
        QImage img(size, size, QImage::Format_ARGB32_Premultiplied);
        img.fill(f.size() > 3 && !f[3].isEmpty() ? QColor(f[3]) : QColor(Qt::transparent));
        QPainter p(&img);
        p.setRenderHints(QPainter::Antialiasing | QPainter::SmoothPixmapTransform | QPainter::TextAntialiasing);
        r.render(&p, QRectF(0, 0, size, size));
        p.end();
        if (!img.save(f[1])) { fprintf(stderr, "SAVEFAIL %s\n", qPrintable(f[1])); ++failed; }
    }
    return failed ? 1 : 0;
}
