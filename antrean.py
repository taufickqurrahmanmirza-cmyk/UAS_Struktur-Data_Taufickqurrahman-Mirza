# Node untuk Queue
class QueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Class Queue (linked list, FIFO) - bersifat umum, bisa dipakai untuk
# antrean paket maupun untuk BFS pada Graph
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.jumlah = 0

    # Menambahkan data ke belakang antrean
    def enqueue(self, data):
        node_baru = QueueNode(data)

        if self.rear is None:
            self.front = node_baru
            self.rear = node_baru
        else:
            self.rear.next = node_baru
            self.rear = node_baru

        self.jumlah += 1

    # Mengambil data paling depan (None jika antrean kosong)
    def dequeue(self):
        if self.front is None:
            return None

        data = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        self.jumlah -= 1
        return data

    # Melihat data paling depan
    def peek(self):
        if self.front is None:
            return None

        return self.front.data

    # Menampilkan seluruh antrean
    # format_item: fungsi untuk mengubah satu data menjadi teks
    def tampilkan_antrean(self, format_item=str):
        if self.front is None:
            print("Antrean masih kosong.")
            return

        sekarang = self.front

        print("\n===== ANTREAN PENGIRIMAN =====")

        nomor = 1
        while sekarang is not None:
            print(f"{nomor}. {format_item(sekarang.data)}")
            sekarang = sekarang.next
            nomor += 1

    # Memeriksa apakah antrean kosong
    def is_empty(self):
        return self.front is None

    # Menghitung jumlah antrean
    def size(self):
        return self.jumlah
