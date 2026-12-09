#include <QApplication>
#include "GobangWindow.h"

int main(int argc,char *argv[]) {
    QApplication app(argc,argv);
    GobangWindow window;
    window.show();
    return app.exec();
}