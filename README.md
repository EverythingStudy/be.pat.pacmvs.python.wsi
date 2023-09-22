### Nacos
```
pip install nacos-sdk-python

D:\Python39\envs\flaskdemo\Scripts\python.exe -m pip install --upgrade pip

```



### 0. 技术选型
| 方向 | 选择 | 说明 |
| --- | --- | --- |
| Python | Python3.7.2 |  |
| web framework | Flask |  | 
| db | MySQL | 通过pymysql连接 |
| cache | redis |  |
| concurrency | uwsgi/gevent |  |
| message | 阿里云mns | 非官方python-mns-sdk |

### 同步代码到开发环境
```
rsync -r server/ root@api-dev.plt.aiphsn.com:/mnt/deploy/ducg/ducg-api/
```

    
### docker启动服务
```
docker run -it -w /mnt/deploy/server -e ENV=dev registry.cn-qingdao.aliyuncs.com/aiphsn/ducg-api:v1.0-1601221255 python main.py
```

docker run -it -v $PWD:/mnt/source -w /mnt/source/ node:12.16.1 bash -c "npm install && npm run build"

### 1. 如何进入Flask的shell环境
ENV=dev python

```
from initapp import app,db
```
或

```angular2html 
ENV=dev FLASK_APP=initapp.py flask shell
```

### 2.写完model后如何创建table
**eg.**
```
from models.user import User
from initapp import db
User.__table__.create(bind=db.engine)

from models.plant import PlantCategory
from initapp import db
PlantCategory.__table__.create(bind=db.engine)

from models.plant import Plant
from initapp import db
Plant.__table__.create(bind=db.engine)

from models.order import CommodityServicePlan
from initapp import db
CommodityServicePlan.__table__.create(bind=db.engine)

from models.order import CommodityExpertService
from initapp import db
CommodityExpertService.__table__.create(bind=db.engine)

from models.order import Order
from initapp import db
Order.__table__.create(bind=db.engine)

from models.rights import UserSubscriptionPlant
from initapp import db
UserSubscriptionPlant.__table__.create(bind=db.engine)

from models.diagnosis import AIDiagnosis
from initapp import db
AIDiagnosis.__table__.create(bind=db.engine)

from models.blog import BlogCategory, Blog
from initapp import db
BlogCategory.__table__.create(bind=db.engine)
Blog.__table__.create(bind=db.engine)

from models.diagnosis import ExpertDiagnosisRecord
from initapp import db
ExpertDiagnosisRecord.__table__.create(bind=db.engine)

from models.diagnosis import RecognitionRecord
from initapp import db
RecognitionRecord.__table__.create(bind=db.engine)

from models.diagnosis import DiagnosisRecord
from initapp import db
DiagnosisRecord.__table__.create(bind=db.engine)

from models.merchant import Merchant
from initapp import db
Merchant.__table__.create(bind=db.engine)

from models.user import AppUser, App
from initapp import db
AppUser.__table__.create(bind=db.engine)
App.__table__.create(bind=db.engine)

from models.common import Feedback
from initapp import db
Feedback.__table__.create(bind=db.engine)

from models.common import AppVersion
from initapp import db
AppVersion.__table__.create(bind=db.engine)

from models.common import AD
from initapp import db
AD.__table__.create(bind=db.engine)

from models.disease import Disease
from initapp import db
Disease.__table__.create(bind=db.engine)

from models.package import AppVersion
from initapp import db
AppVersion.__table__.create(bind=db.engine)


from models.package import AppVersion, AppChannel, AppVersionChannelPackage
from initapp import db
AppVersion.__table__.create(bind=db.engine)
AppChannel.__table__.create(bind=db.engine)
AppVersionChannelPackage.__table__.create(bind=db.engine)

from models.admin_account import AdminRole
from initapp import db
AdminRole.__table__.create(bind=db.engine)

from models.admin_account import AdminMenu, AdminPermission, AdminRolePermission
from initapp import db
AdminRolePermission.__table__.create(bind=db.engine)
AdminMenu.__table__.create(bind=db.engine)
AdminPermission.__table__.create(bind=db.engine)

```

**创建所有表**
```
import initapp
from initapp import db
from common.util import import_all_models
import_all_models()
for model in db.Model.__subclasses__():
    model.__table__.create(bind=db.engine)


```

```

```


### 3.修改表结构改如何操作
DBA通过sql修改


#### 4. 不同环境的配置如何区分
通过环境变量来控制连接不同环境,在configs目录下，每个环境一个配置文件

发送验证码
```
curl -XPOST --header "APIKEY: L04UQGArdTeHbcJZt2vq2aNvWOZV0CUd" --header "Content-Type: application/json" "https://fmis.improveus.cn/fmis/api/v1/user/pwd/find/send_code" -d '{"email": "liuke@daixiaomi.com"}'
```

验证
```buildoutcfg
curl -XPOST --header "APIKEY: L04UQGArdTeHbcJZt2vq2aNvWOZV0CUd" --header "Content-Type: application/json" "https://fmis.improveus.cn/fmis/api/v1/user/pwd/find/reset" -d '{"email": "liuke@daixiaomi.com", "emailCode": "tPdBrHpF", "newPwd": "123"}' | python -c 'import sys,json;data=json.loads(sys.stdin.read()); print(json.dumps(data, ensure_ascii=False, indent=4))'
```
```buildoutcfg
curl -XPOST --header "APIKEY: L04UQGArdTeHbcJZt2vq2aNvWOZV0CUd" --header "Content-Type: application/json" "https://fmis.improveus.cn/fmis/api/v1/user/pwd/find/reset" -d '{"email": "liuke@daixiaomi.com", "emailCode": "LmmLcTQS", "newPwd": "123"}' | python -m json.tool
```

生成密码
```bash
python3.7 -c "import hashlib;m = hashlib.md5();m.update(('ouH5bG8lk1Wckyf@' + 'admin' + 'Bf8gwT3TOk22olEY').encode());print(m.hexdigest())"
```