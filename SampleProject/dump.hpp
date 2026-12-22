#pragma once
#include <iostream>

using namespace std;

void initStatement() {
	cout << "init statement\n";
}
void endStatement() {
	cout << "end statement\n";
}
bool condition() {
	cout << "condition\n";
	return true;
}
void showForControlFlow() {
	int counter = 0;
	for (initStatement(); condition(); endStatement()) {
		cout << "body\n";
		if (counter++ == 10) break;
	}
}
