def test_storyboard():

    storyboard = {
        "storyboard":[
            {
                "scene_number":1,
                "caption":"Beginning"
            },
            {
                "scene_number":2,
                "caption":"Ending"
            }
        ]
    }

    assert len(storyboard["storyboard"]) >= 2