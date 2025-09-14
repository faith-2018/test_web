from logbook import Logger, StreamHandler, FileHandler
import sys

class conf():
    # 表示 logcon 是静态方法：无需实例化conf类，可直接通过conf.logcon()调用
    @staticmethod
    def logcon():
        """
        对外提供一个可直接调用的方法（conf.logcon()），
        获取配置好的日志记录器，让日志能输出到控制台，便于查看自动化测试过程中的日志信息。
        """
        log = Logger('HRM系统测试自动化日志')
        StreamHandler(sys.stdout).push_application()
        return log