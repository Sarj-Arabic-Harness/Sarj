var defaultModule = angular.module('defaultModule', ['ngRoute', 'ngSanitize']);
defaultModule.config(['$routeProvider', function ($routeProvider) {
        $routeProvider.when('/', { templateUrl: 'WebParts/Menu/Templates/list.aspx', controller: "EduServices.Menu.List" });
    }]);
var EduServices;
(function (EduServices) {
    var Menu;
    (function (Menu) {
        defaultModule.service("dataContext", function ($http, $q) {
            if (!window.location.hash.endsWith('/')) {
                window.location.href = '/WebParts/SCES';
                return;
            }
            var context = new DataContext(new EduServices.DomainContext());
            context.DomainContext.$http = $http;
            context.DomainContext.$q = $q;
            return context;
        });
        var DataContext = /** @class */ (function () {
            function DataContext(domainContext) {
                this.DomainContext = domainContext;
                this.Controller = new List(domainContext);
            }
            return DataContext;
        }());
        Menu.DataContext = DataContext;
        var List = /** @class */ (function () {
            function List(domainContext) {
                this.DomainContext = domainContext;
            }
            List.prototype.GetMenuWebPartDisplayGroupPolicyEntries = function (addToSessionStorage) {
                var deferred = this.DomainContext.$q.defer();
                if (addToSessionStorage == undefined)
                    addToSessionStorage = false;
                this.DomainContext.LoadFromApi({ method: 'GET', url: 'nSIS/Menu/MenuWebPartDisplayGroupPolicyEntries' }, 'MenuWebPartDisplayGroupPolicyEntry', deferred, addToSessionStorage);
                return deferred.promise;
            };
            return List;
        }());
        Menu.List = List;
    })(Menu = EduServices.Menu || (EduServices.Menu = {}));
})(EduServices || (EduServices = {}));
//# sourceMappingURL=default.js.map