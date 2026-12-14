#include <cstring>
#include <iostream>
#include <string>

using namespace std;

struct node {
    node* next[26];
    bool nd;
    node() {
        memset(next, 0, sizeof(next));
        nd = false;
    }
};

void insert(node* p, const string& s) {
    for (char c : s) {
        int idx = c - 'a';
        if (idx < 0 || idx >= 26) continue;
        if (!p->next[idx]) {
            p->next[idx] = new node();
        }
        p = p->next[idx];
    }
    p->nd = true;
}

void print(node* start, string& s) {
    if (start->nd) {
        cout << s << "\n";
    }
    for (int i = 0; i < 26; i++) {
        if (start->next[i]) {
            s += static_cast<char>('a' + i);
            print(start->next[i], s);
            s.pop_back();
        }
    }
}

bool find(node* p, const string& s) {
    for (char c : s) {
        int idx = c - 'a';
        if (idx < 0 || idx >= 26 || !p->next[idx]) {
            return false;
        }
        p = p->next[idx];
    }
    string t = s;
    print(p, t);
    return p->nd;
}

void destroy(node* p) {
    if (!p) return;
    for (int i = 0; i < 26; i++) {
        destroy(p->next[i]);
    }
    delete p;
}

int main() {
    node* head = new node();
    int n;
    if (cin >> n) {
        for (int i = 0; i < n; i++) {
            string word;
            cin >> word;
            insert(head, word);
        }
        string query;
        if (cin >> query) {
            find(head, query);
        }
    }
    destroy(head);
    return 0;
}
