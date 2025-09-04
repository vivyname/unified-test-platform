import xml.etree.ElementTree as ET
from xml.dom import minidom

class XMLHelper:
    """XML处理辅助类，提供XML解析和生成功能"""
    
    @staticmethod
    def parse_file(file_path):
        """解析XML文件，返回根元素"""
        try:
            tree = ET.parse(file_path)
            return tree.getroot()
        except Exception as e:
            raise ValueError(f"解析XML文件失败: {str(e)}")
    
    @staticmethod
    def parse_string(xml_str):
        """解析XML字符串，返回根元素"""
        try:
            return ET.fromstring(xml_str)
        except Exception as e:
            raise ValueError(f"解析XML字符串失败: {str(e)}")
    
    @staticmethod
    def get_element_text(element, xpath):
        """通过XPath获取元素的文本内容"""
        elem = element.find(xpath)
        return elem.text if elem is not None else None
    
    @staticmethod
    def get_elements(element, xpath):
        """通过XPath获取元素列表"""
        return element.findall(xpath)
    
    @staticmethod
    def create_element(tag, text=None, **attributes):
        """创建新的XML元素"""
        elem = ET.Element(tag,** attributes)
        if text is not None:
            elem.text = text
        return elem
    
    @staticmethod
    def to_string(root, pretty_print=True):
        """将XML元素转换为字符串"""
        rough_string = ET.tostring(root, 'utf-8')
        if not pretty_print:
            return rough_string.decode('utf-8')
        
        # 格式化XML
        reparsed = minidom.parseString(rough_string)
        return reparsed.toprettyxml(indent="  ", encoding='utf-8').decode('utf-8')
    
    @staticmethod
    def write_to_file(root, file_path, pretty_print=True):
        """将XML元素写入文件"""
        xml_str = XMLHelper.to_string(root, pretty_print)
        with open(file_path, 'w', encoding='utf-8') as f:
            # 去除pretty_print可能产生的空行
            lines = [line for line in xml_str.split('\n') if line.strip()]
            f.write('\n'.join(lines))
    
