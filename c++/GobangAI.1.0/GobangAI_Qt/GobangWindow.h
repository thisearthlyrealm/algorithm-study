//
// Created by Administrator on 2026/6/27.
//

#ifndef GOBANGAI_QT_GOBANGWINDOW_H
#define GOBANGAI_QT_GOBANGWINDOW_H

#include <QWidget>
#include <QPushButton>
#include <Qlabel>
#include <QPainter>
#include <QMouseEvent>
#include <vector>
using namespace std;

class GobangWindow:public QWidget {
    Q_OBJECT
private:
    QPushButton* restartButton;
    QPushButton* undoButton;
    QLabel* statusLabel;

    const int boardSize=15;
    const int margin=40;
    const int cellSize=36;
    const int pieceRadius=14;
    vector<vector<int>> board;

    void initBoard();
    void drawBoard(QPainter& painter);
    void drawPieces(QPainter& painter);
    bool getBoardPos(int mouseX,int mouseY,int& row,int& col);
private slots:
    void restartGame();
    void undoMove();
protected:
    void paintEvent(QPaintEvent* event) override;
    void mousePressEvent(QMouseEvent* event) override;
public:
    GobangWindow(QWidget* parent=nullptr);

};


#endif //GOBANGAI_QT_GOBANGWINDOW_H
