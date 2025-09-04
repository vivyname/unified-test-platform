class POFactory:
    @staticmethod
    def create_page(page_class, driver):
        """创建页面对象实例"""
        return page_class(driver)

    @staticmethod
    def get_page_by_name(page_name, driver, page_mapping):
        """根据页面名称从映射中获取页面对象"""
        if page_name in page_mapping:
            page_class = page_mapping[page_name]
            return page_class(driver)
        raise ValueError(f"未找到名为 {page_name} 的页面对象")
