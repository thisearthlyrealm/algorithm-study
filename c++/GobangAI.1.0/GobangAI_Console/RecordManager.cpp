//
// Created by Administrator on 2026/6/26.
//

// 保存对局记录。
// 将对局时间、对战模式、胜负结果和每一步棋谱追加写入record.txt文件。
#include "RecordManager.h"
#include <iostream>
#include <fstream>
#include <ctime>
using namespace std;

void RecordManager::saveRecord(const string &mode,const string &result,const vector<string>& moves) {
    ofstream fout("../record.txt",ios::app);
    if (!fout) {
        cout<<"Failed to open record file."<<endl;
        return;
    }
    time_t now=time(nullptr);
    string timeStr=ctime(&now);
    if (!timeStr.empty() && timeStr.back()=='\n') {
        timeStr.pop_back();
    }

    fout<<"Time: "<<timeStr<<endl;
    fout<<"Mode: "<<mode<<endl;
    fout<<"Result: "<<result<<endl;
    fout<<"Moves: "<<endl;
    for (int i=0;i<moves.size();i++) {
        fout<<moves[i]<<endl;
    }
    fout<<"-----------------------------"<<endl;
    fout.close();
}

// 显示历史对局记录。
// 从record.txt中逐行读取内容并输出到控制台。
void RecordManager::showRecords() {
    ifstream fin("../record.txt");
    if (!fin) {
        cout<<"No records yet."<<endl;
        cout<<endl;
        return;
    }

    cout<<endl;
    cout<<"===== Game Records ====="<<endl;
    string line;
    bool empty=true;

    while (getline(fin,line)) {
        empty=false;
        cout<<line<<endl;
    }

    if (empty) {
        cout<<"No records yet."<<endl;
    }
    cout<<endl;
    fin.close();
}
