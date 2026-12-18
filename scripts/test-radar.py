"""Regression tests using local, synthetic inputs only. Nothing is published."""
import unittest
from copy import deepcopy
from datetime import timedelta, date
from radar import ROOT, read, merge, unique


class RadarTests(unittest.TestCase):
    def setUp(self):
        self.base = read(ROOT/'data/catalog.json')
        today = max([self.base['asof']]+[t['radar']['date'] for t in self.base['items'] if 'radar' in t])
        self.batch = {
            'date': today, 'items': [{
                'name': 'Example test sensor', 'op': 'add', 'version': '1.0',
                'url':'https://example.org/test-sensor', 'source':'https://example.org/release/v1',
                'why': '仅用于离线验证，不会写入目录。',
                'fields': {'group':'shm','kind':'软件与库','mode':'P','use':'模拟条目',
                           'license':'MIT','terms':'https://example.org/license','check':'页面'}
            }]
        }
        self.added = merge(self.base, self.batch)
        self.item = self.batch['items'][0]

    def test_repeat_and_update(self):
        self.assertEqual(self.base['items'], self.added['items'][:-1])
        self.assertEqual(self.added, merge(self.added, self.batch))
        self.batch['date']=(date.fromisoformat(self.batch['date'])+timedelta(days=1)).isoformat()
        self.assertEqual(self.added, merge(self.added, self.batch))
        self.item.update(op='update',version='2.0',fields={'note':'兼容性说明'})
        result=merge(self.added,self.batch)
        self.assertEqual(len(result['items']),len(self.added['items']))
        self.assertEqual(result,merge(result,self.batch))
        self.assertEqual('更新',result['items'][-1]['radar']['change'])
        self.assertEqual('兼容性说明',result['items'][-1]['note'])

    def test_reject_stale_conflicting_or_unsafe(self):
        for key,value in [('name','example-test-sensor'),('url',self.item['url']+'/'),
                          ('op','delete'),('name','<script>'),('source','javascript:void'),
                          ('source','https://example.org/api?key=private'),('url','https://localhost/x'),
                          ('why','[link](not-public)'),('why','=FORMULA()'),('private','note')]:
            test=deepcopy(self.batch)
            test['items'][0][key]=value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                merge(self.added,test)
        self.batch['date']='2000-01-01'
        with self.assertRaises(ValueError):
            merge(self.base,self.batch)

    def test_incomplete_and_duplicate(self):
        with self.assertRaises(ValueError):
            unique([('x',0),('x',1)])
        repeated=deepcopy(self.batch)
        repeated['items']*=2
        with self.assertRaises(ValueError):
            merge(self.base,repeated)
        for key in ('group','terms','license','mode','check','use'):
            test=deepcopy(self.batch)
            del test['items'][0]['fields'][key]
            with self.assertRaises(ValueError):
                merge(self.base,test)
        self.item['fields'].update(kind='技能与连接器',mode='K')
        with self.assertRaises(ValueError):
            merge(self.base,self.batch)


if __name__=='__main__':
    unittest.main()
