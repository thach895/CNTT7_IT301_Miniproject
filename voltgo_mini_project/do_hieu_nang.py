"""Đo thời gian lấy hết phần tử của list, LinkedQueue và deque."""

import timeit
from collections import deque

from ctdl import LinkedQueue


def do_goi_het(cac_n):
    ket_qua = []

    for n in cac_n:
        # Dựng dữ liệu trước khi bấm giờ để chỉ đo thao tác lấy phần tử.
        ds_list = list(range(n))
        hang_lien_ket = LinkedQueue()
        hang_deque = deque()

        for i in range(n):
            hang_lien_ket.enqueue(i)
            hang_deque.append(i)

        ms_list = timeit.timeit(
            lambda: [ds_list.pop(0) for _ in range(len(ds_list))],
            number=1
        ) * 1000

        ms_linked = timeit.timeit(
            lambda: [hang_lien_ket.dequeue() for _ in range(n)],
            number=1
        ) * 1000

        ms_deque = timeit.timeit(
            lambda: [hang_deque.popleft() for _ in range(n)],
            number=1
        ) * 1000

        ket_qua.append((
            n,
            round(ms_list, 1),
            round(ms_linked, 1),
            round(ms_deque, 1)
        ))

    return ket_qua
