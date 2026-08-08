class Solution:
    def getRow(self, rowIndex):
        row = [1]

        for i in range(rowIndex):
            row.append(row[-1] * (rowIndex - i) // (i + 1))

        return row
