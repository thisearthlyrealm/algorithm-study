//
// Created by Administrator on 2026/6/24.
//

// ChessBoard类负责维护五子棋棋盘状态。
// 主要功能包括棋盘初始化、棋盘显示、合法落子判断、撤销落子、胜负判断等。
// 棋盘中0表示空位，1表示黑棋X，2表示白棋O。
#ifndef GOBANGAI_CHESSBOARD_H
#define GOBANGAI_CHESSBOARD_H

#include <vector>
constexpr int BOARD_SIZE = 15;
using namespace std;
class ChessBoard {
private:
    vector<vector<int>> board;
    [[nodiscard]]char getSymbol(int value) const;
public:
    ChessBoard();
    void init();
    void show() const;
    [[nodiscard]] bool inBoard(int x,int y) const;
    [[nodiscard]] bool canMove(int x,int y) const;
    bool place(int x,int y,int player);
    void remove(int x,int y);
    [[nodiscard]] bool checkWin(int x,int y,int player) const;
    [[nodiscard]] bool isFull() const;
    [[nodiscard]] int getCell(int x,int y) const;
};


#endif //GOBANGAI_CHESSBOARD_H
