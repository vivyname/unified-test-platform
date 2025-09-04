# 导入必要的模块
import threading  # 用于多线程编程
import time       # 用于时间相关操作
import random     # 用于生成随机数
from queue import Queue  # 用于创建线程安全的队列

# 定义测试用例列表
# 每个测试用例是一个字典，包含ID、名称和执行时长
TEST_CASES = [
    {"id": "TC001", "name": "登录测试", "duration": 1},  # 测试用例1
    {"id": "TC002", "name": "搜索测试", "duration": 2},  # 测试用例2
    {"id": "TC003", "name": "购物车测试", "duration": 3},  # 测试用例3
    {"id": "TC004", "name": "支付测试", "duration": 2},  # 测试用例4
    {"id": "TC005", "name": "注册测试", "duration": 1},  # 测试用例5
]

# 创建任务队列 - 用于存储待执行的测试任务
# Queue是线程安全的队列实现
task_queue = Queue()

# 创建结果队列 - 用于存储测试执行结果
result_queue = Queue()

# 定义工作节点函数
# 每个工作节点运行在单独的线程中
def worker(worker_id):
    """
    工作节点函数，从任务队列获取任务并执行
    
    参数:
        worker_id: 工作节点的唯一标识符
    """
    # 工作节点持续运行，直到收到停止信号
    while True:
        # 从任务队列获取任务
        # get()方法会阻塞直到队列中有任务可用
        task = task_queue.get()
        
        # 检查是否收到停止信号（None表示停止）
        if task is None:
            # 收到停止信号，退出循环
            break
            
        # 打印工作节点开始执行任务的信息
        print(f"[Worker {worker_id}] 执行: {task['id']} ({task['name']})")
        
        # 模拟测试执行 - 实际项目中这里会执行真正的测试代码
        # 使用sleep模拟测试执行时间
        time.sleep(task['duration'])
        
        # 随机生成测试结果（80%概率成功，20%概率失败）
        # random.random()生成0到1之间的随机浮点数
        success = random.random() > 0.2
        
        # 构建结果字典
        result = {
            'id': task['id'],       # 测试用例ID
            'name': task['name'],   # 测试用例名称
            'worker': worker_id,    # 执行该任务的工作节点ID
            'success': success,     # 测试是否成功
            'error': "超时错误" if not success else None  # 失败时的错误信息
        }
        
        # 将结果放入结果队列
        result_queue.put(result)
        
        # 通知任务队列当前任务已完成
        # 这是为了支持task_queue.join()功能
        task_queue.task_done()

# 定义调度器函数
def scheduler():
    """
    调度器函数，负责分发任务和收集结果
    """
    # 将测试用例添加到任务队列
    for case in TEST_CASES:
        # 将每个测试用例放入任务队列
        task_queue.put(case)
    
    # 等待所有任务完成
    # join()方法会阻塞，直到所有任务都被处理并标记为完成
    task_queue.join()
    
    # 发送停止信号给所有工作节点
    # 向任务队列添加None值作为停止信号
    # 每个工作节点收到None后会停止运行
    for _ in range(3):  # 因为我们有3个工作节点
        task_queue.put(None)
    
    # 收集所有结果
    results = []  # 存储所有结果的列表
    # 循环直到结果队列为空
    while not result_queue.empty():
        # 从结果队列获取结果
        result = result_queue.get()
        # 将结果添加到结果列表
        results.append(result)
    
    # 生成并打印测试报告
    print("\n===== 测试报告 =====")
    # 打印总测试用例数
    print(f"总测试用例数: {len(TEST_CASES)}")
    
    # 计算成功和失败的测试用例数量
    # 使用列表推导式统计成功数量
    success_count = sum(1 for r in results if r['success'])
    # 失败数量 = 总数 - 成功数
    print(f"成功: {success_count}")
    print(f"失败: {len(TEST_CASES) - success_count}")
    
    # 打印详细结果
    print("\n详细结果:")
    # 遍历所有结果并打印详细信息
    for result in results:
        # 根据测试结果确定状态描述
        status = "成功" if result['success'] else f"失败: {result['error']}"
        # 打印测试用例ID、名称、状态和执行工作节点
        print(f"- {result['id']} ({result['name']}): {status} (Worker {result['worker']})")

# 主程序入口
if __name__ == "__main__":
    # 创建工作节点线程列表
    workers = []  # 用于存储工作节点线程
    
    # 创建并启动3个工作节点线程
    for i in range(3):  # 创建3个工作节点
        # 创建线程，目标函数是worker，参数是工作节点ID（从1开始）
        t = threading.Thread(target=worker, args=(i+1,))
        # 设置线程为守护线程，这样主线程退出时会自动结束这些线程
        t.daemon = True
        # 启动线程
        t.start()
        # 将线程添加到工作节点列表
        workers.append(t)
    
    # 创建并启动调度器线程
    # 调度器运行在单独的线程中
    scheduler_thread = threading.Thread(target=scheduler)
    # 启动调度器线程
    scheduler_thread.start()
    # 等待调度器线程完成
    scheduler_thread.join()
    
    # 所有任务完成后打印结束信息
    print("\n测试完成!")