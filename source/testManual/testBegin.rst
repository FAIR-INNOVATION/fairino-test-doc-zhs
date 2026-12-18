开始文档示例(一级标题)
============================================

.. toctree:: 
	:maxdepth: 5

首先，非常感谢您选购我们公司的FR系列协作机器人产品。我们的产品是经过多次精心设计和测试，以确保能够满足您各方面的需求。

请您仔细阅读本产品用户手册，以确保您能够正确地使用我们的产品并获得最佳的使用体验。如果您在使用过程中遇到任何问题，请参阅使用手册中的故障排除部分，或与我们的售后人员联系。我们非常感谢您的支持和信任，期待为您提供更好的服务和产品。

文字提示示例(二级标题)
----------------------------------------------------

.. important:: FARINO配套的电源线仅供FARINO机器人使用。无法用于除机器人以外的电气设备上。

.. warning:: FARINO配套的电源线仅供FARINO机器人使用。无法用于除机器人以外的电气设备上。

.. note:: FARINO配套的电源线仅供FARINO机器人使用。无法用于除机器人以外的电气设备上。

步骤示例(三级标题)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. 列表步骤展示

当您订购一个FR系列协作机器人后，您会收到一个箱子。里面包含：

- **协作机器人一台**
- **按钮盒一个**
- **控制箱一个（含控制箱线缆一根）**

.. Step1\Step2步骤示例 

本手册包含机器人安装编程的指导信息。手册包括：

**Step1**：机器人的机械安装和电气安装...

**Step2**：机器人示教及编程...

本手册面向的机器人集成商，集成商应接受过基本的机械电气培训，并熟悉初级编程概念。

.. 1、2序号步骤示例 也可用1. #. #. 写法可自动排序

登录成功后系统进入“初始界面”，主要包含：

1. 法奥LOGO；
2. 菜单栏缩放按钮；
3. 菜单栏；
4. 机器人控制区
5. 机器人状态区；
6. 三维模拟机器人——三维场景操作；
7. 三维模拟机器人——机器人本体操作；
8. 机器人配套功能；
9. 机器人及配套功能状态。

表格示例(四级标题)
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

.. 表格示例  - | xxx，表示可换行

.. centered:: 表格 1-1 遵循的相关标准

.. list-table::
   :widths: 30 70
   :header-rows: 0
   :align: center

   * - **标准**
     - **定义**

   * - 2004/108/EC:2004
     - EMC Directive:  Directive 2004/108/EC of the European Parliament and of the Council of 15 December 2004 on the approximation of the laws of the Member
       States relating to electromagnetic compatibility and  repealing Directive 89/336/EEC

   * - EN ISO 13850:2008
     - Safety of machinery:  Emergency stop - Principles for design

   * - EN ISO 13849-1:2008
     - Safety of machinery:  Safety-related parts of control systems - Part 1: General principles of design

   * - EN ISO 13849-2:2012
     - Safety of machinery:  Safety-related parts of control systems - Part 2: Validation

   * - EN ISO 12100:2010
     - Safety of machinery:  General principles of design, risk assessment and risk reduction

   * - EN ISO 10218-1:2011
     - Industrial robots:  Safety  Note: Content equivalent to ANSI/RIA R.15.06-2012, Part 1

   * - ISO/TS 15066: 2016
     - Safety requirements for collaborative industrial robot  Robots and robotic devices —Collaborative robots

   * - 内部24V电源
     - | 1-2 路：200mA
       | 3-8 路：100mA
       | 9-16路：60mA

图片示例(五级标题)
************************************************************************************

小图标图片示例：

.. note:: 
   .. image:: images/002.png
      :width: 0.75in
      :height: 0.75in
      :align: left

   名称：**手动模式**
   
   作用：机器人手动模式，进行机器人示教操作

.. 图片示例 :width: 6in控制图片大小，图片内文字不要大于文档文字内容

图片示例：

.. figure:: images/001.png
   :width: 6in
   :align: center

.. centered:: 图表 2.1‑1 程序编程界面

代码示例(六级标题)
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

.. centered:: xxx代码示例
  
.. code-block:: 
   :linenos:

   function Getbit(X,Bit)
   return ((X&(1<<Bit))>>Bit)
   end

   if(Getbit(GetRobotState(),0)==1)then
   local SetParams={B6=3}
   SetWeldParams(SetParams)
   while(1)
   do
   IwdgTaskHandle()
   MainLoop()
   UpDownLoadHandle()

**文档更新中注意事项**：

1. 图片内文字大小不要大于正文文字；
#. 文档文字大小保持统一，不要出现图片突然变大/变小；
#. 区分中英文标点符号格式；
#. 正文内容不要一长串，可适当分行；
#. 文档图片必须清晰，若模糊不清晰的可适当放大或缩小； 
#. 若涉及操作步骤，需分步骤进行描述;
#. 截图图片不能出现标注框、文字和其他与功能不相关内容；
#. 版本说明和文档内容不能涉及其他公司名称，可用特定名称字符代替；
#. 法奥机器人，不要翻译成FAO或者Fawbots，FaoRobotics等，英文名是FAIRINO；
#. 版文档上线完成后，将远程GitHub项目设置为私有。