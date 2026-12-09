//
// Created by Administrator on 2026/6/27.
//

#include "GobangWindow.h"

GobangWindow::GobangWindow(QWidget* parent):QWidget(parent) {
    setWindowTitle("Gobang AI System");
    setFixedSize(680,620);
    setStyleSheet("background-color: rgb(238,200,140);");

    restartButton=new QPushButton("Restart",this);
    restartButton->setGeometry(540,40,100,35);

    undoButton=new QPushButton("Undo",this);
    undoButton->setGeometry(540,85,100,35);

    statusLabel=new QLabel("Black X move",this);
    statusLabel->setGeometry(520,150,150,35);

    connect(restartButton,&QPushButton::clicked,this,&GobangWindow::restartGame);
    connect(undoButton,&QPushButton::clicked,this,&GobangWindow::undoMove);
    initBoard();
}
void GobangWindow::initBoard() {
    board.assign(boardSize,vector<int>(boardSize,0));
}
void GobangWindow::paintEvent(QPaintEvent* event) {
    Q_UNUSED(event);
    QPainter painter(this);
    painter.setRenderHint(QPainter::Antialiasing,true);
    drawBoard(painter);
    drawPieces(painter);
}
void GobangWindow::drawBoard(QPainter& painter) {
    painter.setPen(QPen(Qt::black,2));
    for (int i=0;i<boardSize;i++) {
        int pos=margin+i*cellSize;
        painter.drawLine(margin,pos,margin+(boardSize-1)*cellSize,pos);
        painter.drawLine(pos,margin,pos,margin+(boardSize-1)*cellSize);
    }
    painter.setBrush(Qt::black);
    int star[5][2]={{3,3},{3,11},{7,7},{11,3},{11,11}};
    for (int i=0;i<5;i++) {
        int row=star[i][0];
        int col=star[i][1];
        int x=margin+col*cellSize;
        int y=margin+row*cellSize;
        painter.drawEllipse(QPoint(x,y),4,4);
    }
}
void GobangWindow::drawPieces(QPainter& painter) {
    for (int i=0;i<boardSize;i++) {
        for (int j=0;j<boardSize;j++) {
            if (board[i][j]==0) continue;
            int x=margin+j*cellSize;
            int y=margin+i*cellSize;
            if (board[i][j]==1) {
                painter.setBrush(Qt::black);
                painter.setPen(Qt::black);
                painter.drawEllipse(QPoint(x,y),pieceRadius,pieceRadius);
            }else if (board[i][j]==2) {
                painter.setBrush(Qt::white);
                painter.setPen(QPen(Qt::black,2));
                painter.drawEllipse(QPoint(x,y),pieceRadius,pieceRadius);
            }
        }
    }
}
bool GobangWindow::getBoardPos(int mouseX,int mouseY,int& row,int& col) {
    int boardLeft=margin;
    int boardTop=margin;
    int boardRight=margin+(boardSize-1)*cellSize;
    int boardBottom=margin+(boardSize-1)*cellSize;

    if(mouseX<boardLeft-cellSize/2||mouseX>boardRight+cellSize/2) return false;
    if(mouseY<boardTop-cellSize/2||mouseY>boardBottom+cellSize/2) return false;

    col=(mouseX-margin+cellSize/2)/cellSize;
    row=(mouseY-margin+cellSize/2)/cellSize;

    if(row<0||row>=boardSize||col<0||col>=boardSize) return false;

    return true;
}
void GobangWindow::mousePressEvent(QMouseEvent* event) {
    int row,col;

    if(!getBoardPos(event->pos().x(),event->pos().y(),row,col)) {
        return;
    }

    if(board[row][col]!=0) {
        statusLabel->setText("Invalid move");
        return;
    }

    board[row][col]=1;
    statusLabel->setText("Black placed");

    update();
}
void GobangWindow::restartGame() {
    statusLabel->setText(tr("Restart clicked"));
}
void GobangWindow::undoMove() {
    statusLabel->setText(tr("Undo clicked"));
    update();
}