# -*- coding: utf-8 -*-

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class ItemStrategy:
    def update(self, item):
        raise NotImplementedError("Subclasses must implement update()")


class NormalItemStrategy(ItemStrategy):
    def update(self, item):
        item.sell_in -= 1
        if item.quality > 0:
            item.quality -= 1
        if item.sell_in < 0 and item.quality > 0:
            item.quality -= 1


class AgedBrieStrategy(ItemStrategy):
    def update(self, item):
        item.sell_in -= 1
        if item.quality < 50:
            item.quality += 1
        if item.sell_in < 0 and item.quality < 50:
            item.quality += 1


class SulfurasStrategy(ItemStrategy):
    def update(self, item):
        pass


class BackstagePassStrategy(ItemStrategy):
    def update(self, item):
        item.sell_in -= 1
        if item.sell_in < 0:
            item.quality = 0
            return
        if item.quality < 50:
            item.quality += 1
            if item.sell_in < 10 and item.quality < 50:
                item.quality += 1
            if item.sell_in < 5 and item.quality < 50:
                item.quality += 1


class ConjuredItemStrategy(ItemStrategy):
    def update(self, item):
        item.sell_in -= 1
        degrade = 2
        if item.sell_in < 0:
            degrade *= 2
        item.quality = max(0, item.quality - degrade)


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def get_strategy(self, item):
        name = item.name
        if "Aged Brie" in name:
            return AgedBrieStrategy()
        elif "Sulfuras" in name:
            return SulfurasStrategy()
        elif "Backstage" in name:
            return BackstagePassStrategy()
        else:
            return NormalItemStrategy()

    def update_quality(self):
        for item in self.items:
            strategy = self.get_strategy(item)
            strategy.update(item)
