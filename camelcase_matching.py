'''
1023 Camelcase Matching
https://leetcode.com/problems/camelcase-matching/description/

Given an array of strings queries and a string pattern, return a boolean array answer where answer[i] is true if queries[i] matches pattern, and false otherwise.

A query word queries[i] matches pattern if you can insert lowercase English letters into the pattern so that it equals the query. You may insert a character at any position in pattern or you may choose not to insert any characters at all.


Example 1:
Input: queries = ["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"], pattern = "FB"
Output: [true,false,true,true,false]
Explanation: "FooBar" can be generated like this "F" + "oo" + "B" + "ar".
"FootBall" can be generated like this "F" + "oot" + "B" + "all".
"FrameBuffer" can be generated like this "F" + "rame" + "B" + "uffer".

Example 2:
Input: queries = ["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"], pattern = "FoBa"
Output: [true,false,true,false,false]
Explanation: "FooBar" can be generated like this "Fo" + "o" + "Ba" + "r".
"FootBall" can be generated like this "Fo" + "ot" + "Ba" + "ll".

Example 3:
Input: queries = ["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"], pattern = "FoBaT"
Output: [false,true,false,false,false]
Explanation: "FooBarTest" can be generated like this "Fo" + "o" + "Ba" + "r" + "T" + "est".

Constraints:
1 <= pattern.length, queries.length <= 100
1 <= queries[i].length <= 100
queries[i] and pattern consist of English letters.

Solution:
1. Linear traversal of string

Let P = len(pattern),
p = 0 # index of pattern string
q = 0 # index of query string

We read a character, one by one, from query and pattern.
Let,
current char in query = query[q]
current char in pattern = pattern[p]

Two cases:
Case 1. If pattern[p] == query[q], then advance both pointers.
            p++
            q++

Case 2: If pattern[p] != query[q], then:
            a) it could be that query[q] is a lowercase char and not present in pattern. This is excuseable. We advance q by 1 but not advance p (since pattern[p] has not been matched yet)
            b) it could be that query[q] is an uppercase char and not present in pattern. This is not excuseable. This is a mismatch since every uppercase char in query must be present in the pattern. Thus, we set match=False and break

Finally, once we have finished reading all the characters in the query but
some characters in the pattern have not been matched yet, then p will point
to a position < P. This is a mismatch

Time: O(NQ), Space: O(1), N = no. of queries, Q = avg len of a query

https://youtu.be/nF2IWTtdKjQ?t=3293


'''
from typing import List

def camelMatch(queries: List[str], pattern: str) -> List[bool]:
    ''' Time: O(NQ), Space: O(1), Q = avg len of a query  '''
    #N = len(queries)
    P = len(pattern)
    result = []
    for query in queries:
        match = True
        p = 0 # pointer to pattern
        q = 0 # pointer to query
        while q < len(query):
            if p < P and query[q] == pattern[p]:
                q += 1
                p += 1
            else: # pattern char and query char do not match
                if query[q].isupper():
                    # query[q] is an uppercase char not found in pattern
                    # -> match = False
                    match = False
                    break
                else: # q points to a lower case char -> skip char
                    q += 1

        # read the entire query but some characters of pattern
        # still not matched, then declare match = False
        if p < P:
            match = False
        result.append(match)
    return result


def run_tests():
    tests = [(["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"], "FB", [True,False,True,True,False]),
    (["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"], "FoBa", [True,False,True,False,False]),
    (["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"], "FoBaT", [False,True,False,False,False]),
    ]

    for test in tests:
        queries, pattern, ans = test[0], test[1], test[2]
        print(f"\nqueries = {queries}")
        print(f"pattern = {pattern}")
        result = camelMatch(queries, pattern)
        passed = (ans == result)
        print(f"match = {result}")
        assert passed == True, f"Test case failed"
        print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()