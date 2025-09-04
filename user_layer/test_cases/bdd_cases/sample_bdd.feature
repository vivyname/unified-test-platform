Feature: 用户登录
  Scenario: 正确用户名和密码登录
    Given 用户在登录页面
    When 输入正确的用户名和密码
    Then 登录成功，进入首页
