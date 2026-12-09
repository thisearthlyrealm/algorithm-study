//
// Created by Administrator on 2026/6/25.
//

// Player是玩家抽象基类。
// 人类玩家和AI玩家都继承该类，并通过重写move()函数实现不同的落子方式。
// 这样Game类可以通过Player指针统一管理不同类型的玩家，体现多态思想。
#ifndef GOBANGAI_PLAYER_H
#define GOBANGAI_PLAYER_H

#include "ChessBoard.h"
#include <string>
#include <utility>
using namespace std;
class Player {
protected:
    int piece;
    string name;
public:
    Player(int piece, string name);
    virtual ~Player();

    [[nodiscard]] int getPiece() const;
    [[nodiscard]] string getName() const;

    // 纯虚函数，表示玩家的落子行为。
    // HumanPlayer通过键盘输入坐标，LocalAIPlayer通过AI算法计算坐标。
    virtual pair<int,int> move(ChessBoard& chessBoard)=0;
};


#endif //GOBANGAI_PLAYER_H
