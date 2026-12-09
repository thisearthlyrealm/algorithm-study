#include <iostream>
#include <stack>
using namespace std;
class MyQueue {
    stack<int> in,out;
public:
    void push(int x) {
        in.push(x);
    }
    int pop() {
        if (out.empty()) {
            while (!in.empty()) {
                out.push(in.top());
                in.pop();
            }
        }
        int x=out.top();
        out.pop();
        return x;
    }
    int peek() {
        if (out.empty()) {
            while (!in.empty()) {
                out.push(in.top());
                in.pop();
            }
        }
        return out.top();
    }
    bool empty() {
        return in.empty()&&out.empty();
    }
};
int main() {
    MyQueue q;
    q.push(1);
    q.push(2);
    cout<<q.peek()<<endl;    // 1
    cout<<q.pop()<<endl;     // 1
    cout<<q.empty()<<endl;   // false
    return 0;
}
