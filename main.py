"""One Perfect Dish: Nasi Goreng (Indonesian fried rice).

Writes one concrete Indonesian recipe in Chinese to ENTRY_OUTPUT
(or /output/entry.txt): wok-hei technique, fresh-ground bumbu spice
paste, kecap manis caramelised at the end. Every ingredient carries
grams and a share of the total weight; every step carries a
see / smell / hear checkpoint plus exact seconds or grams.
"""

import os

# The dish, in short: Nasi Goreng — Indonesian fried rice, done the
# home-cook way. The signature is wok hei over high heat, a fresh-ground
# bumbu spice paste fried until fragrant, and kecap manis caramelised
# along the wok's edge at the end. This file's only output is the
# full recipe text below, written in Chinese.
RECIPE = """印尼炒饭 Nasi Goreng · 铁锅镬气与现磨香料酱
招牌技法：铁锅大火镬气，现磨香料酱（bumbu）先煸出油香，甜酱油最后沿锅边淋入焦糖化。香料酱是灵魂：红葱头给甜、蒜给香、辣椒给辣、虾酱给咸鲜，缺一样味道就塌一半。全程大火不停手，锅铲从锅底翻起，别压米饭，压了就出浆粘锅。上桌先闻到镬气焦香与虾酱的咸鲜，米粒微焦、蛋香打底，一口先甜后辣。米饭须用隔夜冷饭，粒粒干爽才炒得出镬气；现煮的饭太湿，下锅就成糊。
备料：鸡腿肉切1厘米丁，少许盐抓匀；米饭捏散，青葱切段，酸橙对半切。
【用料·两人份·共617克】
隔夜冷米饭300克（48.6%）·鸡蛋2个约100克（16.2%）·鸡腿肉80克（13.0%）·红葱头40克（6.5%）·蒜15克（2.4%）·红辣椒10克（1.6%）·甜酱油30克（4.9%）·虾酱5克（0.8%）·青葱10克（1.6%）·酸橙1个约10克（1.6%）·食用油15克（2.4%）·盐2克（0.3%）

【步骤】
1 香料酱：红葱头、蒜、辣椒、虾酱捣成粗酱，闻到生辣呛味即成，约2分钟。
2 煎蛋：油烧至微微冒烟，下蛋30秒定型，见边缘金黄焦边，盛出切条；别煎老，边缘焦脆、蛋黄微溏，拌进饭里最香。
3 炒酱：同一锅下香料酱，中火炒90秒，闻到香味转浓、酱色变深、油呈橘红。
4 炒饭：米饭下锅，大火翻炒120秒，米粒粒粒分开、锅边噼啪作响。
5 调味：甜酱油沿锅边淋入，炒60秒，见酱汁收干、米粒裹上焦糖光泽；甜酱油别直接倒米饭上，沿锅边淋，遇热瞬间焦糖化，香气才冲得起来；鸡肉丁预先炒熟，此时拌入。
6 出锅：关火撒青葱，挤半个酸橙，闻到酸香与焦香交融即成；配煎蛋、黄瓜片、现炸虾片，咬下去咔嚓一声。
【上桌检查】米粒干爽分明、微焦不粘；入口先甜后辣，虾酱鲜味打底；趁热吃，冷了镬气就散了。配冰红茶一杯解腻，虾片现炸，现炸的才脆，放五分钟就回软。常见失误：火太小、酱放太早、饭太湿——三样占一样，镬气就没了；宁可火大一点，也别中小火慢慢焖。吃的时候先别拌匀，扒一口焦香的锅巴边，再拌开吃第二口。"""


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
