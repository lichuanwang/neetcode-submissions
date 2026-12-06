/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
#include <algorithm>
using namespace std;
class Solution {
public:
    int diameterOfBinaryTree(TreeNode* root) {
        int res = 0;
        TreeNode * curr = root;
        helper(curr, res);
        return res;
    }
    int helper(TreeNode* root, int& res) {
        if (root == NULL) {
            return 0;
        }
        int left = helper(root->left, res);
        int right = helper(root->right, res);
        if (left + right > res) {
            res = left + right;
        }
        return max(left, right) + 1;
    }
};
