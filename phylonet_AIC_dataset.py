#!/usr/bin/env python3
"""
PhyloNet模型选择脚本 - 单数据集版本（包含AIC、AICc和BIC）
使用方法：修改下面的配置参数，然后运行 python3 phylonet_single_dataset.py
"""

import os
import math

# ==================== 配置参数 - 请修改这里 ====================
# 每次运行前只需修改这部分参数

# 1. 数据集基本信息
DATASET_NAME = "Group_complex"       # 数据集名称（仅用于显示）
SPECIES_NUM = 8                     # 物种/外类群总数
GENE_TREE_NUM = 3381                # 基因树数量

# 2. 文件路径 - 根据你的实际情况修改
BASE_PATH = "/data/user010/project2/14/phylonet/Group_complex"

# ==================== 函数定义 ====================
def extract_log_prob(file_path):
    """
    从.resultout文件中提取Total log probability
    """
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        
        # 多种模式尝试匹配
        import re
        
        # 尝试查找包含"log probability"的行
        lines = content.split('\n')
        for line in reversed(lines):  # 从最后开始找，通常结果在末尾
            if "probability:" in line.lower():
                # 提取数字（可能为负数）
                numbers = re.findall(r"[-+]?\d*\.\d+|\d+", line)
                if numbers:
                    return float(numbers[0])
        
        # 如果没找到，尝试直接搜索数字模式（通常最后一行是数字）
        for line in reversed(lines):
            numbers = re.findall(r"^[-+]?\d*\.\d+|\d+$", line.strip())
            if numbers:
                try:
                    return float(numbers[0])
                except:
                    pass
        
        return None
        
    except Exception as e:
        print(f"  读取文件出错: {e}")
        return None

def calculate_aicc(aic, k, n):
    """
    计算AICc值
    公式: AICc = AIC + (2k(k+1))/(n-k-1)
    其中: k = 参数数量, n = 样本量（基因树数量）
    注意：当n <= k+1时，分母为0或负数，无法计算AICc
    """
    if n <= k + 1:
        return None  # 无法计算AICc
    correction = (2 * k * (k + 1)) / (n - k - 1)
    return aic + correction

def analyze_dataset():
    """
    分析单个数据集的所有杂交次数结果
    """
    print(f"\n{'='*70}")
    print(f"PhyloNet模型选择分析 - {DATASET_NAME}")
    print(f"{'='*70}")
    print(f"数据集: {DATASET_NAME}")
    print(f"基础路径: {BASE_PATH}")
    print(f"物种数: {SPECIES_NUM}")
    print(f"基因树数: {GENE_TREE_NUM}")
    print(f"{'='*70}")
    
    # 计算BIC需要的ln(n)
    ln_n = math.log(GENE_TREE_NUM)
    
    results = []
    
    # 分析0-5次杂交
    for h in range(6):
        # 构建文件路径
        file_path = f"{BASE_PATH}/Hybrid{h}/{h}.resultout"
        
        print(f"\n分析杂交次数 h={h}:")
        print(f"  文件: {file_path}")
        
        # 检查文件是否存在
        if not os.path.exists(file_path):
            print(f"  ?? 文件不存在，跳过")
            results.append({
                'h': h, 'k': 0, 'logL': None, 
                'aic': None, 'aicc': None, 'bic': None, 'valid': False
            })
            continue
            
        # 检查文件大小
        file_size = os.path.getsize(file_path)
        if file_size == 0:
            print(f"  ?? 文件为空，跳过")
            results.append({
                'h': h, 'k': 0, 'logL': None, 
                'aic': None, 'aicc': None, 'bic': None, 'valid': False
            })
            continue
            
        # 提取对数似然值
        logL = extract_log_prob(file_path)
        
        if logL is None:
            print(f"  ?? 无法提取log概率值")
            # 显示文件末尾内容帮助调试
            try:
                with open(file_path, 'r') as f:
                    lines = f.readlines()
                    last_lines = lines[-3:] if len(lines) >= 3 else lines
                    print(f"  文件末尾内容:")
                    for line in last_lines:
                        print(f"    {line.rstrip()}")
            except:
                pass
            
            results.append({
                'h': h, 'k': 0, 'logL': None, 
                'aic': None, 'aicc': None, 'bic': None, 'valid': False
            })
            continue
            
        print(f"  提取的logL值: {logL}")
        
        # 计算参数数量 k = 2*物种数 - 2 + 3*杂交次数
        k = 14 + 3 * h  # 因为物种数=8，所以2*8-2=14
        
        # 计算AIC、AICc和BIC
        aic = 2 * k - 2 * logL
        aicc = calculate_aicc(aic, k, GENE_TREE_NUM)
        bic = k * ln_n - 2 * logL
        
        print(f"  参数数量 k: {k}")
        print(f"  AIC值: {aic:.4f}")
        
        # 修复这里：不能直接在格式说明符中使用条件表达式
        if aicc is not None:
            print(f"  AICc值: {aicc:.4f}")
        else:
            print(f"  AICc值: 无法计算 (n={GENE_TREE_NUM}, k={k}, n≤k+1?)")
        
        print(f"  BIC值: {bic:.4f}")
        
        # 保存结果
        results.append({
            'h': h, 'k': k, 'logL': logL, 
            'aic': aic, 'aicc': aicc, 'bic': bic, 'valid': True
        })
    
    return results, ln_n

def print_results_table(results, ln_n):
    """
    以表格形式打印结果
    """
    if not any(r['valid'] for r in results):
        print(f"\n?? 没有有效的分析结果，请检查文件路径和内容")
        return None, None, None
    
    print(f"\n{'='*110}")
    print(f"{DATASET_NAME} - 模型比较结果")
    print(f"{'='*110}")
    print(f"{'杂交次数':^10} {'参数(k)':^10} {'logL':^15} {'AIC':^18} {'AICc':^18} {'BIC':^18}")
    print(f"{'-'*110}")
    
    # 只过滤有效结果用于比较
    valid_results = [r for r in results if r['valid']]
    
    # 找出最优AIC、AICc和BIC（注意：AICc可能为None）
    best_aic = min(valid_results, key=lambda x: x['aic']) if valid_results else None
    valid_aicc_results = [r for r in valid_results if r['aicc'] is not None]
    best_aicc = min(valid_aicc_results, key=lambda x: x['aicc']) if valid_aicc_results else None
    best_bic = min(valid_results, key=lambda x: x['bic']) if valid_results else None
    
    for r in results:
        if r['valid']:
            # 标记最优值
            aic_mark = " ★AIC" if r == best_aic else ""
            aicc_mark = " ★AICc" if best_aicc and r == best_aicc else ""
            bic_mark = " ★BIC" if r == best_bic else ""
            
            aicc_value = f"{r['aicc']:.4f}" if r['aicc'] is not None else "N/A"
            
            print(f"{r['h']:^10} {r['k']:^10} {r['logL']:^15.4f} "
                  f"{r['aic']:^18.4f}{aic_mark} {aicc_value:^18}{aicc_mark} "
                  f"{r['bic']:^18.4f}{bic_mark}")
        else:
            print(f"{r['h']:^10} {'-':^10} {'提取失败':^15} {'-':^18} {'-':^18} {'-':^18}")
    
    print(f"{'-'*110}")
    
    # 输出计算参数
    print(f"\n?? 计算参数:")
    print(f"  物种数: {SPECIES_NUM}")
    print(f"  基因树数: {GENE_TREE_NUM}")
    print(f"  ln(n)用于BIC: {ln_n:.4f}")
    print(f"  参数公式: k = 2*物种数-2 + 3*杂交次数 = {2*SPECIES_NUM-2} + 3*h")
    print(f"  AICc公式: AICc = AIC + (2k(k+1))/(n-k-1)，当n > k+1时")
    
    return best_aic, best_aicc, best_bic

def print_recommendations(best_aic, best_aicc, best_bic):
    """
    打印模型选择建议
    """
    if not best_aic or not best_bic:
        print(f"\n?? 无法提供模型建议，没有有效结果")
        return
    
    print(f"\n{'='*70}")
    print(f"模型选择建议 - {DATASET_NAME}")
    print(f"{'='*70}")
    
    print(f"1. 基于AIC的最优模型: 杂交次数 h={best_aic['h']}")
    print(f"   AIC值: {best_aic['aic']:.4f}")
    print(f"   logL值: {best_aic['logL']:.4f}")
    
    if best_aicc:
        print(f"\n2. 基于AICc的最优模型: 杂交次数 h={best_aicc['h']}")
        print(f"   AICc值: {best_aicc['aicc']:.4f}")
        print(f"   logL值: {best_aicc['logL']:.4f}")
    else:
        print(f"\n2. 基于AICc的最优模型: 无法计算（样本量不足或模型太复杂）")
    
    print(f"\n3. 基于BIC的最优模型: 杂交次数 h={best_bic['h']}")
    print(f"   BIC值: {best_bic['bic']:.4f}")
    print(f"   logL值: {best_bic['logL']:.4f}")
    
    print(f"\n4. 模型差异分析:")
    
    # 收集所有有效结果计算Δ值
    valid_results = [r for r in results if r['valid']]
    
    print(f"   {'杂交次数':<10} {'ΔAIC':<12} {'ΔAICc':<12} {'ΔBIC':<12}")
    print(f"   {'-'*50}")
    
    for r in valid_results:
        delta_aic = r['aic'] - best_aic['aic']
        delta_aicc = r['aicc'] - best_aicc['aicc'] if r['aicc'] is not None and best_aicc else None
        delta_bic = r['bic'] - best_bic['bic']
        
        delta_aicc_str = f"{delta_aicc:.2f}" if delta_aicc is not None else "N/A"
        print(f"   h={r['h']:<8} {delta_aic:<12.2f} {delta_aicc_str:<12} {delta_bic:<12.2f}")
    
    print(f"\n5. 解释说明:")
    print(f"   ? ΔAIC/ΔAICc/ΔBIC < 2: 模型差异不显著")
    print(f"   ? 2 < ΔAIC/ΔAICc/ΔBIC < 10: 有意义的差异")
    print(f"   ? ΔAIC/ΔAICc/ΔBIC > 10: 很强的证据支持")
    
    # 检查模型选择的一致性
    selected_models = set()
    selected_models.add(best_aic['h'])
    if best_aicc:
        selected_models.add(best_aicc['h'])
    selected_models.add(best_bic['h'])
    
    if len(selected_models) > 1:
        print(f"\n?? 注意: 不同准则选择了不同的最优模型!")
        print(f"   ? AIC推荐: h={best_aic['h']}")
        if best_aicc:
            print(f"   ? AICc推荐: h={best_aicc['h']}")
        print(f"   ? BIC推荐: h={best_bic['h']}")
        print(f"   ? 建议结合生物学意义进行最终判断")
    else:
        print(f"\n? 所有准则一致推荐: h={best_aic['h']}")

def save_to_text(results, best_aic, best_aicc, best_bic, ln_n):
    """
    将结果保存到文本文件
    """
    if not any(r['valid'] for r in results):
        return
    
    # 生成输出文件名
    output_file = f"{DATASET_NAME}_model_selection_results.txt"
    
    with open(output_file, 'w') as f:
        f.write(f"{'='*70}\n")
        f.write(f"PhyloNet模型选择结果 - {DATASET_NAME}\n")
        f.write(f"{'='*70}\n\n")
        
        f.write(f"数据集: {DATASET_NAME}\n")
        f.write(f"路径: {BASE_PATH}\n")
        f.write(f"物种数: {SPECIES_NUM}\n")
        f.write(f"基因树数: {GENE_TREE_NUM}\n")
        f.write(f"ln(n)用于BIC: {ln_n:.4f}\n\n")
        
        f.write(f"{'杂交次数':<12} {'参数(k)':<10} {'logL':<15} {'AIC':<15} {'AICc':<15} {'BIC':<15}\n")
        f.write(f"{'-'*70}\n")
        
        for r in results:
            if r['valid']:
                aic_mark = " (AIC最优)" if r == best_aic else ""
                aicc_mark = " (AICc最优)" if best_aicc and r == best_aicc else ""
                bic_mark = " (BIC最优)" if r == best_bic else ""
                
                aicc_value = f"{r['aicc']:.4f}" if r['aicc'] is not None else "N/A"
                
                f.write(f"h={r['h']:<10} {r['k']:<10} {r['logL']:<15.4f} "
                       f"{r['aic']:<15.4f}{aic_mark} {aicc_value:<15}{aicc_mark} "
                       f"{r['bic']:<15.4f}{bic_mark}\n")
            else:
                f.write(f"h={r['h']:<10} {'-':<10} {'提取失败':<15} {'-':<15} {'-':<15} {'-':<15}\n")
        
        f.write(f"{'-'*70}\n\n")
        
        if best_aic and best_bic:
            f.write(f"最优模型建议:\n")
            f.write(f"  基于AIC: h={best_aic['h']} (AIC={best_aic['aic']:.4f})\n")
            if best_aicc:
                f.write(f"  基于AICc: h={best_aicc['h']} (AICc={best_aicc['aicc']:.4f})\n")
            else:
                f.write(f"  基于AICc: 无法计算最优模型\n")
            f.write(f"  基于BIC: h={best_bic['h']} (BIC={best_bic['bic']:.4f})\n\n")
            
            if best_aicc and len(set([best_aic['h'], best_aicc['h'], best_bic['h']])) > 1:
                f.write(f"注意: 不同准则选择了不同的最优模型!\n")
                f.write(f"  - AIC倾向于更复杂的模型 (h={best_aic['h']})\n")
                f.write(f"  - AICc倾向于: h={best_aicc['h'] if best_aicc else 'N/A'}\n")
                f.write(f"  - BIC倾向于更简洁的模型 (h={best_bic['h']})\n")
    
    print(f"\n?? 结果已保存到: {output_file}")

# ==================== 主程序 ====================
if __name__ == "__main__":
    # 检查基础路径是否存在
    if not os.path.exists(BASE_PATH):
        print(f"? 错误: 基础路径不存在: {BASE_PATH}")
        print(f"请修改脚本开头的 BASE_PATH 参数")
        exit(1)
    
    # 分析数据集
    results, ln_n = analyze_dataset()
    
    # 打印结果表格
    best_aic, best_aicc, best_bic = print_results_table(results, ln_n)
    
    # 打印建议
    print_recommendations(best_aic, best_aicc, best_bic)
    
    # 保存结果
    save_to_text(results, best_aic, best_aicc, best_bic, ln_n)
    
    # 下一步建议
    print(f"\n{'='*70}")
    print(f"下一步操作建议 - {DATASET_NAME}")
    print(f"{'='*70}")
    print(f"1. 根据上面推荐的杂交次数，选择对应的网络文件:")
    print(f"   文件路径: {BASE_PATH}/Hybrid[次数]/[次数].resultout")
    print(f"\n2. 从选中的.resultout文件中找到 'Species Network:' 部分")
    print(f"   将这部分的网络字符串保存为单独的 .net 或 .tre 文件")
    print(f"\n3. 使用可视化工具（如Dendroscope）打开网络文件")
    print(f"\n4. 如需分析另一个数据集，请:")
    print(f"   a. 修改脚本开头的 DATASET_NAME 和 BASE_PATH")
    print(f"   b. 重新运行脚本: python3 phylonet_single_dataset.py")