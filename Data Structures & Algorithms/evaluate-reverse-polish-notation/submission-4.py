class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        operators = ['+', '-', '*', '/']
        for x in tokens:
            if x not in operators:
                st.append(int(x))
            else:
                val1 = st.pop()
                val2 = st.pop()
                match x:
                    case "+":
                        st.append(val2 + val1)
                    case "-":
                        st.append(val2 - val1)
                    case "*":
                        st.append(val2 * val1)
                    case "/":
                        st.append(int(float(val2) / val1))
        
        return st[0]