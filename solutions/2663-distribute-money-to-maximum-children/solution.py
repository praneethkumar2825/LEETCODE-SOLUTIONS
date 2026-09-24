class Solution:
    def distMoney(self, money: int, children: int) -> int:
        if money < children:
            return -1

        
        for eight in range(min(children, money // 8), -1, -1):
            remaining_money = money - eight * 8
            remaining_children = children - eight

           
            if remaining_children == 0:
                if remaining_money == 0:
                    return eight
                continue

            
            if remaining_money < remaining_children:
                continue

           
            if remaining_children == 1 and remaining_money == 4:
                continue

            return eight

        return -1
