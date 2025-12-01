#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
脂肪减重热量计算器
计算每日需要摄入多少热量才能减掉指定重量的脂肪
"""

def calculate_bmr_mifflin_st_jeor(weight_kg, height_cm, age, is_male=True):
    """
    使用Mifflin-St Jeor公式计算基础代谢率(BMR)
    
    参数:
        weight_kg: 体重(公斤)
        height_cm: 身高(厘米)
        age: 年龄(岁)
        is_male: 是否为男性(True/False)
    
    返回:
        BMR (大卡/天)
    """
    if is_male:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    return bmr

def calculate_tdee(bmr, activity_level):
    """
    根据活动水平计算总每日能量消耗(TDEE)
    
    活动水平:
        1.2: 久坐不动(很少或没有运动)
        1.375: 轻度活动(每周1-3天轻度运动)
        1.55: 中度活动(每周3-5天中度运动)
        1.725: 高度活动(每周6-7天高强度运动)
        1.9: 极高活动(体力劳动或每天高强度训练)
    
    参数:
        bmr: 基础代谢率
        activity_level: 活动系数
    
    返回:
        TDEE (大卡/天)
    """
    return bmr * activity_level

def calculate_calorie_deficit_for_fat_loss(fat_grams):
    """
    计算减掉指定重量脂肪所需的热量缺口
    
    参数:
        fat_grams: 要减掉的脂肪重量(克)
    
    返回:
        每日热量缺口(大卡)
    """
    # 1克脂肪 = 9大卡
    calories_per_gram_fat = 9
    return fat_grams * calories_per_gram_fat

def calculate_daily_calorie_intake(weight_kg, height_cm, age, is_male, 
                                   activity_level, target_fat_loss_grams):
    """
    计算每日应摄入的热量
    
    参数:
        weight_kg: 体重(公斤)
        height_cm: 身高(厘米)
        age: 年龄(岁)
        is_male: 是否为男性
        activity_level: 活动水平系数
        target_fat_loss_grams: 每日目标减脂量(克)
    
    返回:
        字典，包含所有计算结果
    """
    # 计算BMR
    bmr = calculate_bmr_mifflin_st_jeor(weight_kg, height_cm, age, is_male)
    
    # 计算TDEE
    tdee = calculate_tdee(bmr, activity_level)
    
    # 计算所需热量缺口
    calorie_deficit = calculate_calorie_deficit_for_fat_loss(target_fat_loss_grams)
    
    # 计算每日应摄入热量
    daily_intake = tdee - calorie_deficit
    
    return {
        'bmr': bmr,
        'tdee': tdee,
        'calorie_deficit': calorie_deficit,
        'daily_calorie_intake': daily_intake,
        'target_fat_loss_grams': target_fat_loss_grams
    }

def main():
    """主函数 - 计算70kg成年男子每日减20g脂肪所需热量"""
    
    # 用户参数
    weight_kg = 70  # 体重70公斤
    height_cm = 175  # 假设身高175cm (如果没有提供，使用平均值)
    age = 30  # 假设年龄30岁 (如果没有提供，使用平均值)
    is_male = True
    target_fat_loss_grams = 20  # 每日减20g脂肪
    
    # 活动水平 (根据实际情况选择)
    # 1.2: 久坐, 1.375: 轻度活动, 1.55: 中度活动, 1.725: 高度活动, 1.9: 极高活动
    activity_level = 1.55  # 假设中度活动
    
    print("=" * 60)
    print("脂肪减重热量计算器")
    print("=" * 60)
    print(f"\n输入参数:")
    print(f"  体重: {weight_kg} 公斤")
    print(f"  身高: {height_cm} 厘米 (估算值)")
    print(f"  年龄: {age} 岁 (估算值)")
    print(f"  性别: {'男性' if is_male else '女性'}")
    print(f"  活动水平: {activity_level} (中度活动)")
    print(f"  目标减脂: {target_fat_loss_grams} 克/天")
    
    # 计算
    result = calculate_daily_calorie_intake(
        weight_kg, height_cm, age, is_male, 
        activity_level, target_fat_loss_grams
    )
    
    print(f"\n计算结果:")
    print(f"  基础代谢率(BMR): {result['bmr']:.0f} 大卡/天")
    print(f"  总每日能量消耗(TDEE): {result['tdee']:.0f} 大卡/天")
    print(f"  减{target_fat_loss_grams}g脂肪所需热量缺口: {result['calorie_deficit']:.0f} 大卡/天")
    print(f"\n  【推荐每日热量摄入】: {result['daily_calorie_intake']:.0f} 大卡/天")
    
    print(f"\n说明:")
    print(f"  - 1克脂肪 = 9大卡")
    print(f"  - 减{target_fat_loss_grams}克脂肪需要 {result['calorie_deficit']:.0f} 大卡的热量缺口")
    print(f"  - 建议每日摄入 {result['daily_calorie_intake']:.0f} 大卡")
    print(f"  - 如果活动量增加，可以适当增加摄入量")
    print(f"  - 如果活动量减少，需要相应减少摄入量")
    
    # 不同活动水平的对比
    print(f"\n不同活动水平下的推荐摄入量:")
    activity_levels = {
        1.2: "久坐不动",
        1.375: "轻度活动",
        1.55: "中度活动",
        1.725: "高度活动",
        1.9: "极高活动"
    }
    
    for level, desc in activity_levels.items():
        tdee = calculate_tdee(result['bmr'], level)
        daily_intake = tdee - result['calorie_deficit']
        print(f"  {desc} ({level}): {daily_intake:.0f} 大卡/天")
    
    print("\n" + "=" * 60)
    print("注意: 以上计算为理论值，实际效果因人而异。")
    print("建议咨询营养师或医生制定个性化方案。")
    print("=" * 60)

if __name__ == "__main__":
    main()
