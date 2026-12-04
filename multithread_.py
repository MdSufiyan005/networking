# multithreading ,multiprocessing and asyncio
"""
concurrency : without it a program processes only one task at a time.

concurrency is all about managing multiple tasks at the same time , 
necessarily simultaneously. task take turns ,creating the illusion 
of multitasking.

parallalism is about running multiple tasks simultaneously, typically
by leveraging multiple CPU cores.

A process has its own memory sapce,resources and execution state.
proesses are isolated from each other, they process can communicate
with each other only via mechanism like inter-process communication (IPC)

types of processes :
1) I/O bound processes :  spend most of its time waiting for input/ouput
operations to complete. eg: files access, network comm,user input . the
cpu sits idle.

2) CPU BOund processes : spend most of the time doing computations eg :
video encoding. this tasks require a lot of CPU time.

Threads : 
every process has at least one thread. it can alos create additional threads.
threads share memory and resources inside a process , meaning they are not isolated
which may result in deadlock,race condition.

Stack - a region of memory used to manage function calls,local variables and control
flows during the program execution.

multithreading : allows process to execute multiple threads concurrently
with threads sharing the same memory and resources.
python's GIL  global interpreter local limits multithreading for  cpu
bound tasks.

GIL - that allows only one thread to hold control of the python interpreter
at any time.

for Multithreaded  I/O bound programs, the GIL is less problematic as
threads release the GIL when waiting for I/O operation

for Multithreaded CPU bounf operationbs the GIL becomes a significant 
bottleneck. Multiple threads competing fort GIL must take turns to execute
the python bytecode.

Multiprocessing : enables a system to run multiple processes in parallel
each with its own memory, GIL and resources. with in each process there 
may be one or more threads.it is more resource intensive due to 
seperate memory and process overhead.

Asyncio :
it uses a single thread to handle multiple tasks.
uses  - async/await

coroutines : these are functions defined with async def. they are the 
core asyncio and represent tasks that can be paused and resumed.
event loop : it maanges the execution of taks.
tasks : when you want a coroutine to actually start running
you tutn it into task - asyncio.create_task()
await : pauses execution of a coroutine. giving control back to the
event loop.
 

multithreading relies on the OS to switch between the threads when
one thread is waiting (preemtive context switching). when a thread
is waiting the os switches to another thread automatically.

asyncio runs a eventloop that schedules tasks. tasks pause themselves when 
waiting for something, like a network response or a file
read. while the task is paused the eventloop switches to another task.

"""
