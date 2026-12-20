
from django.shortcuts import render
from .ml_service import analyze_dataset, compare_all_models
from .models import PredictionHistory


def home(request):

    if request.method == 'POST':

        file = request.FILES['dataset']
        model_name = request.POST['model']

        predictions, metrics = analyze_dataset(file, model_name)

        PredictionHistory.objects.create(
            dataset_name=file.name,
            model_name=model_name,
            total_records=len(predictions),
            normal_count=predictions.count('Normal'),
            attack_count=predictions.count('Attack'),
            accuracy=metrics['accuracy'],
            precision=metrics['precision'],
            recall=metrics['recall'],
            f1_score=metrics['f1_score']
        )

        normal_count = predictions.count('Normal')
        attack_count = predictions.count('Attack')

        comparison_results = None

        if request.POST.get('compare_models') == 'yes':
            file.seek(0)
            comparison_results = compare_all_models(file)

        context = {
            'selected_model': model_name,
            'normal_count': normal_count,
            'attack_count': attack_count,
            'total': len(predictions),
            'predictions': predictions[:100],
            'history': PredictionHistory.objects.all().order_by('-created_at')[:10],
            'evaluation_results': {
                model_name: metrics
            },
            'comparison_results': comparison_results
        }

    return render(request, 'detector/home.html', context)

    history = PredictionHistory.objects.all().order_by('-created_at')[:10]

    return render(request, 'detector/home.html', {'history': history})

