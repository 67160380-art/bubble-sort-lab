class BubbleSorter:
    def __init__(self, data):
        self.data = data

    def show_data(self):
        print(self.data)

    def bubble_sort(self):
        n = len(self.data)
        for i in range(n - 1):
            for j in range(n - i - 1):
                if self.data[j] > self.data[j + 1]:
                    self.data[j], self.data[j + 1] = self.data[j + 1], self.data[j]

# โปรแกรมทดสอบ
if __name__ == "__main__":
    sorter = BubbleSorter([5, 3, 8, 1, 4])
    print("ก่อนเรียง:")
    sorter.show_data()

    sorter.bubble_sort()
    print("หลังเรียง:")
    sorter.show_data()
