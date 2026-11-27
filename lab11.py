# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    #   ...
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def multiply(n):
        return n * 2

    jobs = []
    for num in numbers:
        jobs.append(multiply(num))


    result = await asyncio.gather(*jobs)

    return result


async def fastest(jobs):
    # Outline:
    #   ...
    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    async def completionTime(label, delay):
        await asyncio.sleep(delay)
        return label
   
    tasks = []

    for job in jobs:
        tasks.append(completionTime(job[0],job[1]))

    order = []
    for task in asyncio.as_completed(tasks):
        result = await task
        order.append(result)

    return order[0]


def echo_once(host, port, message):
    # Outline:
    #   ...
    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    with socket.socket() as client:
        client.connect((host,port))
        client.sendall(message.encode())
        msg = client.recv(1024)
        return msg.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    # print(asyncio.run(fastest([("A", 0.06), ("B", 0.02), ("C", 0.04)])))
    pass


if __name__ == "__main__":
    main()
